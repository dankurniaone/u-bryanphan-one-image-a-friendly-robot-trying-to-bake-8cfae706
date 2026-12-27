"""Copy the finished entry image to wherever the judge reads it.

The picture itself is program-drawn by draw.py and committed as
entry.png. This entrypoint only uses the standard library.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def destinations():
    seen = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        seen.append(Path(env))
    seen.append(Path("/output"))
    seen.append(Path.cwd() / "output")
    return seen


def main():
    data = SOURCE.read_bytes()
    if len(data) > 1048576:
        raise SystemExit("entry.png is over the 1 MiB limit")
    written = []
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.png"
            target.write_bytes(data)
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("no writable output folder")
    print("wrote", ", ".join(written))


if __name__ == "__main__":
    main()
