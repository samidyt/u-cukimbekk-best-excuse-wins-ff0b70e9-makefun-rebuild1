"""Best Excuse Wins — entry writer.

Builds the single-sentence excuse for the bounty and drops it into
entry.txt inside the output directory (MAKEFUN_OUTPUT_DIR when set,
otherwise /output). The sentence is checked in-process before anything
is written, so a bad entry can never reach the file.
"""

import os
import re
import sys

EXCUSE = (
    "I finished it Tuesday, then spent three days deciding "
    "if 'finished' was too strong a word."
)

SENTENCE_END = re.compile(r"[.!?]")


def sentence_ok(text):
    """True when text is one clean sentence within the 1-140 char gate."""
    checks = [
        bool(text),
        text == text.strip(),
        1 <= len(text) <= 140,
        len(SENTENCE_END.findall(text)) == 1,
        text.endswith((".", "!", "?")),
    ]
    return all(checks)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(folder, text):
    """Write the checked entry to entry.txt inside folder."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    if not sentence_ok(EXCUSE):
        print("entry failed the gate check", file=sys.stderr)
        return 1
    write_entry(output_dir(), EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
