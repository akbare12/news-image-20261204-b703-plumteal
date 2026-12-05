#!/usr/bin/env python3
"""Copy the pre-rendered 4 Dec 2026 news image to the output dir (stdlib only)."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)  # byte-identical on every run


if __name__ == "__main__":
    main()
