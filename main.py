#!/usr/bin/env python3
"""Hitting-snooze excuse one-liner for the make.fun bounty.

A sleepy person pleading with the alarm itself, treating the
dream like a portfolio that must not be sold early.
"""
import os
from pathlib import Path

# Final wording: five minutes framed as protecting a windfall.
LINE = (
    "Five more minutes, alarm — my dreams just reached the part where "
    "I'm rich, and leaving now would be financially irresponsible."
)


def emit() -> str:
    assert len(LINE) <= 200
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
