#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny excuse for a missed deadline.

The program writes a single sentence to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
from pathlib import Path

EXCUSE = "I finished it Tuesday, then spent three days deciding if 'finished' was too strong a word."


def check_gate(text: str) -> None:
    """Mirror the competition gate: 1-140 chars, non-blank, one sentence."""
    stripped = text.strip()
    if not stripped or len(text) != len(stripped):
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, must be 1-140")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_gate(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
