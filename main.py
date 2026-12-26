"""Hamster Harness Heist, second rescue attempt, rebuilt fresh at dawn.

Six wordless angles were weighed before this frame was chosen: a spoon
ramp up a butter dish, a croissant boat in a sink, a pastry parachute,
a tug-of-war against a cat-shaped shadow, a croissant bridge over a
steaming mug, and this one. The harness wins because the story reads
in a single glance with no caption: red yarn loops the hamster's chest,
runs around its little wooden exercise wheel turned pulley, and knots
around the tip of a croissant many times the hamster's size. The
teaspoon under that tip is the lever, the winding crumb trail behind
them is the distance already travelled, and the jam jar, mug and
morning window say cozy kitchen counter without a single letter.

The picture itself lives in the repository as entry-source.png, copied
in during this build session. This script never embeds image bytes; it
reads that file beside itself through __file__, checks the PNG
signature and dimensions from the header with the standard library
alone, and copies it to entry.png in the output directory the grader
names, so the delivered image is exactly the reviewed image.
"""

import os
import shutil
import struct
import sys
from pathlib import Path


def png_size(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry-source.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry-source.png"
    width, height = png_size(source)
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    if source.stat().st_size > 1024 * 1024:
        raise ValueError("entry-source.png exceeds 1 MiB")
    # Grader names the output folder; local runs fall back beside main.py.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or here)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} {width}x{height} {target.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
