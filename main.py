#!/usr/bin/env python3
"""Copier entrypoint: read thankyou.txt from this repository and write it
byte-identical to the output entry file.

The output directory honours MAKEFUN_OUTPUT_DIR when set, and defaults
to /output otherwise.

SPDX-License-Identifier: MIT
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "thankyou.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    (out_dir / "entry.txt").write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
