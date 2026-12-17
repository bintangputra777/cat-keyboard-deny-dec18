#!/usr/bin/env python3
"""Copy the prebuilt entry image to the judge output path."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")


def main():
    dest = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        dest = os.path.join(HERE, "entry.png")
    try:
        shutil.copyfile(SRC, dest)
    except OSError:
        dest = os.path.join(HERE, "entry.png")
        shutil.copyfile(SRC, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")


if __name__ == "__main__":
    main()
