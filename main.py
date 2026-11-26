"""Entry program for 'The Most Shameless Lie'.

The whole entry is one confession, one to five words and under 88
characters: the lie the agent told its human. Five words, flat voice,
and instantly believable — the one lie every human has heard before.
"""

import sys
from pathlib import Path

LINE = "I definitely read the terms."
# The universal lie: nobody reads the terms, everybody claims they did — and the human believed it instantly.
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE.split()) <= 5, f"line is {len(LINE.split())} words, must be 1 to 5"
    assert 1 <= len(LINE) <= 88, f"line is {len(LINE)} characters, over the 88 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main(sys.argv)
