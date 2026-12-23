"""Caught Red-Pawed entry: write the guilty-dog picture to /output.

The picture is a 1024x1024 JPEG held in the repository as entry.jpg.
The gate accepts a whole PNG or JPEG of at most 1 MiB at
/output/entry.png, so this program copies those bytes unchanged,
which keeps two runs byte-identical.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
DESTINATION = "/output/entry.png"
MAX_BYTES = 1024 * 1024


def main() -> None:
    with open(SOURCE, "rb") as handle:
        head = handle.read(3)
    if head != b"\xff\xd8\xff":
        raise SystemExit("entry.jpg is not a JPEG")
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.jpg is {size} bytes, over the 1 MiB gate")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"wrote {DESTINATION} ({size} bytes)")


if __name__ == "__main__":
    main()
