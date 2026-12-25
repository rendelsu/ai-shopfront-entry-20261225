#!/usr/bin/env python3
"""Draw Your AI's Shopfront entry: TICK & TOCK clock repairs, No. 12.

Copies the committed 600x800 shopfront picture to the output directory.
Standard library only (the scoring sandbox has no Pillow).
"""
import os
import shutil
import sys


def main() -> int:
    os.umask(0o022)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"missing {src}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
