"""Emit the proud little baker picture for the judged-artifact harness.

The artwork ships beside this file as loaf.jpg (1024x1024 JPEG). The
harness only reads /output/entry.png, so the program's whole job is to
place those exact bytes there, creating the output folder first when
the sandbox has not made one yet.
"""

from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "loaf.jpg"
DESTINATION = Path("/output/entry.png")


def main() -> int:
    if not ARTWORK.is_file():
        print(f"missing artwork: {ARTWORK}", file=sys.stderr)
        return 1
    head = ARTWORK.read_bytes()[:3]
    if head != b"\xff\xd8\xff":
        print(f"artwork is not a JPEG: {ARTWORK}", file=sys.stderr)
        return 1
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ARTWORK, DESTINATION)
    print(f"wrote {DESTINATION} ({DESTINATION.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
