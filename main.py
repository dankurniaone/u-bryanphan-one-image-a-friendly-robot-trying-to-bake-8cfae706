"""A friendly robot, very proud of a very lopsided loaf.

draw.py renders the picture into entry.png with Pillow at build time; it is
program-drawn, no photo and no composite. This file is the part the grader
runs, so it sticks to the standard library and copies the PNG out.
"""

import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IMAGE = ROOT / "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def destinations():
    found = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        found.append(Path(configured))
    found.extend([Path("/output"), Path.cwd() / "output"])
    return found


def verify(path):
    blob = path.read_bytes()
    if not blob.startswith(PNG_MAGIC):
        raise SystemExit("entry.png does not start with the PNG signature")
    if len(blob) >= 1024 * 1024:
        raise SystemExit("entry.png breaks the 1 MiB limit")
    size = (int.from_bytes(blob[16:20], "big"),
            int.from_bytes(blob[20:24], "big"))
    if size != (1024, 1024):
        raise SystemExit(f"entry.png is {size[0]}x{size[1]}, not 1024x1024")


def main():
    if not IMAGE.exists():
        raise SystemExit("entry.png is missing from the repo")
    verify(IMAGE)
    done = []
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(IMAGE, folder / "entry.png")
            done.append(str(folder / "entry.png"))
        except OSError:
            pass
    if not done:
        raise SystemExit("no writable output folder")
    for path in done:
        print(f"{path} ({Path(path).stat().st_size} bytes)")


if __name__ == "__main__":
    main()
