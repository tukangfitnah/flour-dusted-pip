#!/usr/bin/env python3
"""Entry program for "Loaf Achieved: A Flour-Dusted Robot's First Sourdough".

Copies this repository's own entry.png (Pip the kitchen robot, flour-dusted
and proud, holding his slumping first sourdough overhead) to the grader's
output folder as entry.png, and prints that path.

Standard library only. No network, no randomness, no clock: two runs
produce the same file, byte for byte.
"""

# Pip's first-loaf moment: flour on his cheeks, triumph in his grip, sourdough held high.
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(dst)


if __name__ == "__main__":
    main()
