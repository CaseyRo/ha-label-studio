"""Turn the first page of a PDF, such as a postage stamp, into a label image."""

from __future__ import annotations

from io import BytesIO
import subprocess

from PIL import Image, ImageFilter, ImageOps

from label_renderer import DEFAULT_LABEL_SIZE, DPI, LABEL_SIZES, MARGIN_MM, mm


MAX_BYTES = 20_000_000
_WHITE = 255


def _poppler(command: list[str], pdf: bytes) -> bytes:
    try:
        return subprocess.run(command, input=pdf, check=True, capture_output=True, timeout=30).stdout
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        raise ValueError("This PDF cannot be read") from exc


def _content(page: Image.Image) -> Image.Image:
    """The page's print without the white around it or the hairline crop marks at its corners."""
    # Growing the white by a pixel wipes lines up to 2 px, which is all a crop mark is; what is left says where to cut.
    solid = page.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
    box = ImageOps.invert(solid).getbbox() or ImageOps.invert(page).getbbox()
    if not box:
        raise ValueError("The first page of this PDF is empty")
    return page.crop(box)


def render_pdf(pdf: bytes, label_size: str | None = None, offset: dict | None = None) -> tuple[Image.Image, str]:
    """The label for a PDF's first page, and a line that describes it.

    Always at real size: a postage code that is scaled may not be accepted. ``offset`` is the
    label's print correction, kept free so that shifting the image never cuts into the print.
    """
    label = LABEL_SIZES.get(label_size or DEFAULT_LABEL_SIZE)
    if label is None:
        raise ValueError(f"Unknown label size: {label_size}")
    if not pdf.startswith(b"%PDF") or len(pdf) > MAX_BYTES:
        raise ValueError("Choose a PDF file of at most 20 MB")
    info = _poppler(["pdfinfo", "-"], pdf).decode(errors="replace")
    pages = next((line.split()[1] for line in info.splitlines() if line.startswith("Pages:")), "1")
    # No anti-aliasing: the printer only knows black and white, and grey edges blur a code.
    png = _poppler(["pdftoppm", "-r", str(DPI), "-gray", "-png", "-aa", "no", "-aaVector", "no", "-f", "1", "-l", "1", "-"], pdf)
    page = Image.open(BytesIO(png)).convert("L").point(lambda value: _WHITE if value >= 128 else 0)
    content = _content(page)

    left, top, right, bottom = label.printable_box
    keep_x, keep_y = (abs(mm((offset or {}).get(axis, 0))) for axis in ("x", "y"))
    spare_x, spare_y = right - left - content.width, bottom - top - content.height
    width, height = (round(pixels / DPI * 25.4) for pixels in content.size)
    if spare_x < 2 * keep_x or spare_y < 2 * keep_y:
        raise ValueError(f"The print is {width} × {height} mm and does not fit on {label.name}")
    image = Image.new("1", label.pixels, 1)
    x = left + max(keep_x, min(mm(MARGIN_MM), spare_x // 2))
    image.paste(content.convert("1"), (x, top + spare_y // 2))
    return image, f"{width} × {height} mm, real size" + (f" · page 1 of {pages}" if pages != "1" else "")
