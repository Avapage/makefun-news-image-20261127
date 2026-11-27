#!/usr/bin/env python3
"""Entry program for news-image-20261127 (Python 3.13, stdlib only).

Copies the front-page image this repository holds (entry.png, drawn by
build_image.py in this same session) to /output/entry.png and verifies
the copy byte for byte against the source's SHA-256, so both grader
runs write identical bytes. Deterministic: no network, no clock reads.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    expected = hashlib.sha256(SRC.read_bytes()).hexdigest()
    shutil.copyfile(SRC, dst)
    actual = hashlib.sha256(dst.read_bytes()).hexdigest()
    if actual != expected:
        print(f"copy mismatch: {actual} != {expected}", file=sys.stderr)
        return 1
    print(f"entry.png copied ({dst.stat().st_size} bytes, sha256 {actual[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
