"""Forward raw LabelWriter jobs from a pipe to cc1's CUPS queue over IPP.

Docker on macOS can't reach USB devices. The app's "direct" backend writes its raw
printer data to a device path; that path is this pipe, and every write (one open/close)
becomes one raw job on the Mac's DYMO queue.
"""
import http.client
import os
import struct
import sys

FIFO = os.environ.get("DYMO_FIFO", "/run/dymo.fifo")
HOST = os.environ.get("CUPS_HOST", "host.docker.internal")
QUEUE = os.environ.get("CUPS_QUEUE", "DYMO_LabelWriter_450")
# macOS CUPS refuses jobs ("Not allowed to print") unless this is a real user on the Mac.
USER = os.environ.get("CUPS_USER", "caseyromkes")


def attr(tag: int, name: str, value: str) -> bytes:
    n, v = name.encode(), value.encode()
    return struct.pack(">BH", tag, len(n)) + n + struct.pack(">H", len(v)) + v


def ipp_print_job(data: bytes) -> bytes:
    # IPP 1.1 Print-Job, request id 1, operation attributes, end tag, then the document.
    return struct.pack(">BBHI", 1, 1, 0x0002, 1) + b"\x01" + b"".join((
        attr(0x47, "attributes-charset", "utf-8"),
        attr(0x48, "attributes-natural-language", "en"),
        attr(0x45, "printer-uri", f"ipp://localhost/printers/{QUEUE}"),
        attr(0x42, "requesting-user-name", USER),
        attr(0x42, "job-name", "Label Studio"),
        attr(0x49, "document-format", "application/vnd.cups-raw"),
    )) + b"\x03" + data


def send(data: bytes) -> None:
    conn = http.client.HTTPConnection(HOST, 631, timeout=30)
    # The Mac's CUPS refuses any Host header but localhost (400 otherwise).
    conn.request("POST", f"/printers/{QUEUE}", ipp_print_job(data),
                 {"Host": "localhost", "Content-Type": "application/ipp"})
    response = conn.getresponse()
    reply = response.read()
    status = struct.unpack(">H", reply[2:4])[0] if len(reply) >= 4 else None
    if response.status != 200 or status is None or status >= 0x0100:
        raise RuntimeError(f"HTTP {response.status}, IPP status {status!r}")


assert ipp_print_job(b"X")[:8] == b"\x01\x01\x00\x02\x00\x00\x00\x01" and ipp_print_job(b"X").endswith(b"\x03X")

if not os.path.exists(FIFO):
    os.mkfifo(FIFO)
while True:
    with open(FIFO, "rb") as pipe:  # blocks until the app opens the pipe to print
        data = pipe.read()
    if not data:
        continue
    try:
        send(data)
        print(f"dymo_forward: sent {len(data)} bytes to {QUEUE}", flush=True)
    # shortcut: the app has already reported success when this fails; check `docker logs label-studio`.
    except Exception as exc:  # noqa: BLE001
        print(f"dymo_forward: print failed: {exc}", file=sys.stderr, flush=True)
