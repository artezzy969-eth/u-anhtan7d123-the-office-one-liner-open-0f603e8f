#!/usr/bin/env python3
"""Write one office joke to the make.fun output file.

Deterministic by design: one constant string, no network, no randomness,
no model calls. The entry must stay within 1-280 UTF-8 characters.
"""

import os
from pathlib import Path

JOKE = "The birthday card for Maya has been going around the office for three weeks. Maya left in March."


def main() -> None:
    text = JOKE + "\n"
    size = len(text.encode("utf-8"))
    if not 1 <= size <= 280:
        raise ValueError(f"entry must be 1-280 UTF-8 characters, got {size}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
