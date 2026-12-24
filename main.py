#!/usr/bin/env python3
"""Moonlight Ramen shopfront entry.

Copies the bundled shopfront picture to the output directory.
The picture is a 600x800 portrait of a giant ramen-bowl shop:
the building itself says what is sold, the sign reads
MOONLIGHT RAMEN, and the number 10 sits beside the door.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "shopfront.jpg")
    with open(source, "rb") as fh:
        picture = fh.read()
    # The gate accepts a whole PNG or JPEG of at most 1 MiB; this
    # picture is a 600x800 JPEG well under that cap. Fail loudly
    # rather than ship a truncated file if the asset ever changes.
    if not picture.startswith(b"\xff\xd8") or len(picture) > 1_048_576:
        raise SystemExit("shopfront.jpg is not a JPEG within the 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".entry.png.tmp")
    with open(tmp, "wb") as fh:
        fh.write(picture)
    os.replace(tmp, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
