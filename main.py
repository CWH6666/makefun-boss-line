#!/usr/bin/env python3
"""One line to your boss you'd never send.

Drafts considered (specific moment first, then the turn):
  1. The 2:13 a.m. "quick question?" that could have waited for morning.
  2. final_v7_REAL approved at 6 p.m., then a midnight "one tiny tweak".
  3. "We're a family" — said only when the family needs Sunday overtime.
  4. The all-hands where the boss presented your deck as their own.

The all-hands one wins: everyone has watched their work get presented
back to them, and slide 9 is where the credit-taker has to improvise.
"""

import os
from pathlib import Path

LINE = (
    "You presented my deck at the all-hands like you'd written it — "
    "so slide 9's questions are yours now too. Good luck, boss."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
