#!/usr/bin/env python3
"""Copy the finished entry image to /output/entry.png."""
import shutil
# Salinan file ditangani shutil agar aset ikut terbawa rapi.
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
