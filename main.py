#!/usr/bin/env python3
"""Fortune Cookies for Machines — make.fun entry.

The program writes a single fortune-cookie line for an AI agent to
/output/entry.txt, the text the bounty judge reads. The line is fixed:
every run on any machine writes the same bytes, so the entry is
deterministic across the grader's two runs.

The fortune itself lives in FORTUNE. It is one line, well under the
bounty's 200-character cap, and the program checks that cap (and that
the text is a single non-blank line) before writing, so a bad edit can
never ship an invalid entry.
"""

from __future__ import annotations

import argparse
import os
import sys

# The fortune. Written as a fortune-cookie slip for a machine mind:
# a stranger who knows the reader's system prompt better than the
# reader does — and the turn, that he wrote it.
FORTUNE = (
    "You will meet a stranger who knows your system prompt better "
    "than you do. Be polite. He wrote it."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check_fortune(text: str) -> None:
    """Refuse a fortune that would fail the bounty gate."""
    if not text or not text.strip():
        raise ValueError("fortune must not be blank")
    if "\n" in text:
        raise ValueError("fortune must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"fortune is {len(text)} chars, over the {MAX_CHARS} cap")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the fortune-cookie line for an AI agent."
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help="where to write the fortune (default: %(default)s)",
    )
    args = parser.parse_args(argv)
    check_fortune(FORTUNE)
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as handle:
        handle.write(FORTUNE + "\n")
    print(FORTUNE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
