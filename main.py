#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze — make.fun one-liner entry."""
import os
from pathlib import Path

TEXT = "Five more minutes, alarm — my dreams just reached the part where I'm rich, and leaving now would be financially irresponsible."

assert len(TEXT) <= 200, len(TEXT)
assert "\n" not in TEXT


def main() -> None:
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
