#!/usr/bin/env python3
"""Copy the pre-rendered front page to the output directory.

Stdlib only, no network, no randomness: the output is a byte copy of
assets/entry.png, so two runs produce identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(HERE, "assets", "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print("wrote " + os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
