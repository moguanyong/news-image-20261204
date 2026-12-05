"""make.fun bounty: Sum up 4 December's world news in one image.

No network, fully deterministic: writes the bundled entry.png
to /output/entry.png. Running it twice produces identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
    except OSError:
        out_dir = os.path.join(HERE, "output")
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)


if __name__ == "__main__":
    main()
