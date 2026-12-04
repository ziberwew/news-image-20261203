#!/usr/bin/env python3
"""Entry point for 'The World in One Day' (news-image-20261203).

The finished newspaper image ships in this repository as entry.png, rendered
locally by render.py from the verified stories in stories.py. This program
only copies that image to the grader's output directory, using nothing but
the Python standard library, so the run is deterministic byte-for-byte and
has no dependency on fonts, libraries or the network at grade time.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"entry image missing from repository: {SOURCE}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    if target.read_bytes() != SOURCE.read_bytes():
        raise SystemExit("copied image differs from the committed entry.png")


if __name__ == "__main__":
    main()
