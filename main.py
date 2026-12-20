"""Wordless image entry: Santa's reindeer caught napping on the job.

The joke is purely visual (sleeping reindeer, loose harness strap,
alarm clock at its nose, loaded sleigh waiting), so this program
only validates the JPEG and copies it out as entry.png.
"""

import os
import shutil

LIMIT = 1024 * 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    size = os.path.getsize(src)
    assert 0 < size <= LIMIT, f"entry.jpg is {size} bytes"
    with open(src, "rb") as f:
        data = f.read()
    assert data[:2] == b"\xff\xd8", "missing JPEG start marker"
    assert data[-2:] == b"\xff\xd9", "missing JPEG end marker"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.png")
    shutil.copyfile(src, dest)
    os.chmod(dest, 0o644)
    print(f"wordless reindeer image ready: {size}/{LIMIT} bytes")


if __name__ == "__main__":
    main()
