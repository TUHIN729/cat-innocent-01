#!/usr/bin/env python3
"""The Sausage Scarf Defence.

One single-frame picture for make.fun's "One Image: The Cat Is Innocent":
a prim orange tabby sits like a blameless statue, eyes serenely shut,
while a string of stolen sausages hangs around its neck like an elegant
scarf and a completely empty plate sits beside it. No caption, no text:
the scarf is the whole confession.

The artwork ships beside this file as sausage-scarf.png (1024x1024).
Running this program writes it to /output/entry.png, where the grader
looks for it. Standard library only, no network, deterministic.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTWORK = os.path.join(HERE, "sausage-scarf.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB


def read_artwork(path):
    """Return the artwork bytes after checking it is a whole, small PNG."""
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"{path} is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{path} is {len(data)} bytes, over the 1 MiB gate")
    # IHDR is the first chunk: width and height are big-endian at bytes 16-24.
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit(f"{path} is {width}x{height}, over the 1024px gate")
    return data


def output_path():
    """Prefer the grader's /output; fall back to ./output for local runs."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.png")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.png")


def main():
    data = read_artwork(ARTWORK)
    destination = output_path()
    with open(destination, "wb") as handle:
        handle.write(data)
    print(f"wrote {destination} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
