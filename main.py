# SPDX-License-Identifier: MIT
"""Three-Word Production Outage Alert: at most 140 characters.

Form first: exactly three words, then a brief parenthetical reason.
The alert is the oldest sentence in engineering; the reason gives
production a personality -- it did not just fail, it filed paperwork.
"""
import os
from pathlib import Path

TEXT = "It Worked Locally (prod has filed a formal complaint, twice)"


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert len(TEXT.split("(")[0].split()) == 3, TEXT
    assert "\n" not in TEXT and TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
