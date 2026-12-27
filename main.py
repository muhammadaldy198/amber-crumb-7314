"""Write the judged image to /output/entry.png.

The picture ships beside this program as entry.jpg; the grader runs
this file with python3 -P -s, so only the standard library is used
and every path is resolved from this file's own location.
"""

import os
import sys


def source_image():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def output_path():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(target_dir, "entry.png")


def main():
    src = source_image()
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > 1048576:
        raise SystemExit("image exceeds the 1 MiB gate")
    with open(dst, "wb") as f:
        f.write(data)
    if os.path.getsize(dst) != len(data):
        raise SystemExit("output write was truncated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
