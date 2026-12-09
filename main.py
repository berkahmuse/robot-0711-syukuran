#!/usr/bin/env python3
"""Funniest 'I'm not a robot' proof — one sentence, body betraying itself at night."""
import os
from pathlib import Path

ENTRY = (
    "My foot spends all night hunting the bed's cold spot like it's owed "
    "money, then immediately complains that it's freezing."
)


def main() -> None:
    # Gate: 1-250 characters, one sentence, at most 25 words.
    assert 1 <= len(ENTRY) <= 250, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
