#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast -- make.fun entry.

The dish is the One-Egg Rosti Nest: one perfect sunny-side-up egg with
a glossy runny yolk, nested in a crispy golden potato rosti, with
chives, smoked paprika and sourdough soldiers -- a single egg stretched
by plain kitchen ingredients into a legendary breakfast.

This program writes the plated photograph (dish.jpg, shipped in this
repository) to /output/entry.png for the judge.

Stdlib only. No network, no local imports, no fonts.
"""

import os
import sys

SOURCE_NAME = "dish.jpg"
OUTPUT_PATH = "/output/entry.png"
MAX_BYTES = 1048576
MAX_DIMENSION = 1024


def find_source():
    """Locate dish.jpg next to this file, else in the working directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (here, os.getcwd()):
        path = os.path.join(base, SOURCE_NAME)
        if os.path.isfile(path):
            return path
    return None


def jpeg_dimensions(data):
    """Return (width, height) from a JPEG byte string, or (None, None)."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None, None
    i = 2
    while i + 1 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker == 0xFF:  # padding byte, step past it
            i += 1
            continue
        if marker == 0xD9 or marker == 0xDA:  # end of image / start of scan
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        if i + 4 > len(data):
            break
        length = int.from_bytes(data[i + 2:i + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):  # baseline / extended / progressive
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        i += 2 + length
    return None, None


def main():
    source = find_source()
    if source is None:
        print("error: %s not found next to main.py" % SOURCE_NAME,
              file=sys.stderr)
        return 1
    with open(source, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        print("error: %s is %d bytes, over the 1 MiB cap"
              % (SOURCE_NAME, len(data)), file=sys.stderr)
        return 1
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        print("error: %s is not a whole JPEG" % SOURCE_NAME, file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(data)
    if width is None:
        print("error: could not read JPEG dimensions", file=sys.stderr)
        return 1
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("error: %dx%d exceeds the 1024x1024 cap" % (width, height),
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        print("error: %s did not round-trip cleanly" % OUTPUT_PATH,
              file=sys.stderr)
        return 1
    print("wrote %s: %d bytes, %dx%d JPEG (one egg, one legendary "
          "breakfast)" % (OUTPUT_PATH, len(data), width, height))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
