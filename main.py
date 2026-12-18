#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry line to entry.txt."""
import os
from pathlib import Path

LINE = (
    "At 12:47 I found the rendang sealed with blue painter's tape under "
    "my wife's note 'FOR GUESTS TOMORROW,' so I ate half, re-taped it, "
    "and wrote below: 'guest count: one, already fed.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
