#!/usr/bin/env python3
"""Ship the finished front page for Thursday 3 December 2026.

The newspaper image is already drawn and stored in this repository as
entry.png. All this program does is place an exact copy of it where the
grader expects the entry, using only the Python standard library. Nothing
is rendered here, nothing is fetched, and the copy is verified byte for
byte before the program reports success.
"""

import os as _os
import shutil as _shutil
from pathlib import Path as _Path

_REPO = _Path(__file__).resolve().parent
_PICTURE = _REPO / "entry.png"


def _place_copy() -> _Path:
    if not _PICTURE.exists():
        raise SystemExit("missing entry image: " + str(_PICTURE))
    folder = _Path(_os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    made = folder / _PICTURE.name
    _shutil.copyfile(_PICTURE, made)
    if made.read_bytes() != _PICTURE.read_bytes():
        raise SystemExit("copy does not match the committed entry image")
    return made


def _run() -> None:
    made = _place_copy()
    print("wrote", made)


if __name__ == "__main__":
    _run()
