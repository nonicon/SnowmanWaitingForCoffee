"""SnowmanWaitingForCoffee entry program.

Copies the pre-rendered 1024x1024 picture that ships beside this file
to /output/entry.png (or $OUTPUT_DIR/entry.png when that is set).
Only the standard library is used: the grader has no extra packages.
"""

import os
import shutil
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Return (width, height) parsed from a PNG IHDR chunk."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("shipped picture is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("shipped picture has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()

    width, height = png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "picture is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if len(data) > MAX_BYTES:
        raise ValueError("picture is %d bytes, over the 1 MiB gate" % len(data))

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents: /output is a mount point in the grader,
    # so the directory itself must never be removed.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    destination = os.path.join(out_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(data)
    print("wrote %s (%dx%d, %d bytes)" % (destination, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
