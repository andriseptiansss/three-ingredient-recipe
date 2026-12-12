#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Revised: parmesan gets an amount and goes on while the pan is
still bubbling, that timing is the whole trick. Writes the recipe
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Gate from RULES.txt: UTF-8, 1 to 160 characters.
"""

import os
from pathlib import Path

LINE = (
    "slice 800g potatoes paper thin, layer them in a pan with 60g "
    "melted butter, bake 45 min at 200C. shave 40g parmesan over it "
    "while it's still bubbling."
)

MIN_LEN = 1
MAX_LEN = 160


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN or not LINE.strip():
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(LINE)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
