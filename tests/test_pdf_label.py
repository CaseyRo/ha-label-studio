import sys
from io import BytesIO
from pathlib import Path

import pytest
from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, str(Path(__file__).parents[1] / "label_studio"))
from label_renderer import LABEL_SIZES
from pdf_label import render_pdf
from test_app import app_module  # noqa: F401


def a4_pdf(width=640, height=240, pages=1):
    """An A4 page at 300 dpi with one black block and hairline crop marks around it."""
    page = Image.new("L", (2480, 3508), 255)
    draw = ImageDraw.Draw(page)
    if width:
        draw.rectangle((100, 200, 99 + width, 199 + height), fill=0)
        for x, y in ((60, 160), (140 + width, 160), (60, 240 + height), (140 + width, 240 + height)):
            draw.line((x - 30, y, x + 30, y), fill=0)
            draw.line((x, y - 30, x, y + 30), fill=0)
    buffer = BytesIO()
    page.save(buffer, format="PDF", resolution=300, save_all=True, append_images=[page] * (pages - 1), quality=100)
    return buffer.getvalue()


def ink(image):
    return ImageOps.invert(image.convert("L")).getbbox()


def test_pdf_prints_at_real_size_without_crop_marks():
    image, message = render_pdf(a4_pdf(), "99010")
    left, top, right, bottom = ink(image)
    assert image.size == LABEL_SIZES["99010"].pixels
    # Within a pixel or two: the PDF page is a fraction off the 300 dpi grid.
    assert abs(right - left - 640) <= 2 and abs(bottom - top - 240) <= 2
    area = LABEL_SIZES["99010"].printable_box
    assert area[0] < left and right < area[2] and area[1] < top and bottom < area[3]
    assert message == "54 × 20 mm, real size"


def test_pdf_keeps_clear_of_the_print_correction():
    # 27 px spare on each side of the block; a 2 mm correction (24 px) fits, 3 mm does not.
    left, _, right, _ = LABEL_SIZES["99010"].printable_box
    pdf = a4_pdf(width=right - left - 54)
    assert ink(render_pdf(pdf, "99010", {"x": -2.0})[0])[0] - left >= 24
    with pytest.raises(ValueError, match="does not fit"):
        render_pdf(pdf, "99010", {"x": -3.0})


@pytest.mark.parametrize("pdf, message", [
    (b"not a pdf", "Choose a PDF"),
    (b"%PDF-1.4 broken", "cannot be read"),
    (a4_pdf(width=0), "empty"),
    (a4_pdf(width=1200, height=1800), "does not fit"),
])
def test_unusable_pdfs_say_why(pdf, message):
    with pytest.raises(ValueError, match=message):
        render_pdf(pdf, "99010")


def test_pdf_endpoints_preview_then_print(app_module):  # noqa: F811
    client = app_module.app.test_client()
    preview = client.post("/api/pdf?label_size=99010", data=a4_pdf(pages=2))
    assert preview.json["image"].startswith("data:image/png;base64,") and preview.json["message"].endswith("page 1 of 2")
    assert not app_module.printed
    assert client.post("/api/pdf/print?label_size=99010", data=a4_pdf()).json["ok"]
    image, copies, rotate = app_module.printed[0]
    assert (copies, rotate) == (1, True) and ink(image)
    refused = client.post("/api/pdf/print?label_size=nope", data=a4_pdf())
    assert refused.status_code == 400 and len(app_module.printed) == 1
