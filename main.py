"""Copy the finished entry image to wherever the grader reads it.

Standard library only. The picture itself is program-drawn by draw.py
and committed next to this file as entry.png.
"""

import os
import shutil


def destinations():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    for folder in (env_dir, "/output", "output", "."):
        if folder and folder not in seen:
            seen.append(folder)
    return seen


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    size = os.path.getsize(source)
    if size == 0 or size > 1024 * 1024:
        raise SystemExit("entry.png is empty or over the 1 MiB gate")
    written = []
    for folder in destinations():
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.png")
            if os.path.abspath(target) != os.path.abspath(source):
                shutil.copyfile(source, target)
            written.append(target)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.png anywhere")
    print("wrote", ", ".join(written))


if __name__ == "__main__":
    main()
