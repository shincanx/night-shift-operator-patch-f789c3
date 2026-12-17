#!/usr/bin/env python3
"""Night Shift Operator mission patch.

The patch artwork ships as patch.png beside this file; the program copies
those exact bytes to entry.png inside $MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "patch.png"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("patch.png is not a PNG")
    if len(data) > 1_048_576:
        raise ValueError("patch.png exceeds the 1 MiB gate")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
