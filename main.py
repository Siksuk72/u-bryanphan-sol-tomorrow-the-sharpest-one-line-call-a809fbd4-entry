#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Builds the entry for make.fun competition
``u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4``.

The program writes exactly one sentence to ``/output/entry.txt``: an exact
SOL/USD price call for tomorrow (10 December 2026) plus the single catalyst
behind it. The call is baked into this file as a constant, so the program is
fully deterministic and runs offline in the harness sandbox.

The call
-------
SOL bounced off its $58.58 flush low and reclaimed $62-63, up about 4% on the
day, but the slide that took it there left the perp book crowded short:
traders shorted the breakdown under $60 while funding went deeply negative.
A short book that size cannot exit quietly. As price holds above $62 and
keeps pressing the $65 shelf, those shorts have to buy back to close, and
they have to do it into thin year-end liquidity, so their own covering
becomes the buying that carries price through $65 and on toward $68.40.
"""

from __future__ import annotations

import os
import re
import sys

# The one-line call. One sentence, one exact target, one catalyst, no hedge.
CALL = (
    "SOL hits $68.40 tomorrow as shorts who piled in under $60 rush to "
    "cover into thin year-end liquidity, their buy-to-close orders driving "
    "price through $65."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def check_call(text: str) -> list[str]:
    """Return a list of gate violations for *text* (empty means it passes)."""
    problems: list[str] = []
    if not text or not text.strip():
        problems.append("call is empty or whitespace only")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"call is {len(text)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    if "\n" in text.strip():
        problems.append("call must be a single line")
    # Exactly one sentence: one terminal full stop, at the end, none inside
    # (decimal points inside prices, e.g. $68.40, are not sentence stops).
    stops = re.sub(r"\d+\.\d+", "", text).count(".")
    if stops != 1 or not text.rstrip().endswith("."):
        problems.append("call must be exactly one sentence ending in a full stop")
    if "tomorrow" not in text.lower():
        problems.append("call must name the day (tomorrow)")
    if not re.search(r"\$\d+(?:\.\d+)?", text):
        problems.append("call must name an exact SOL/USD price target")
    return problems


def main() -> int:
    problems = check_call(CALL)
    if problems:
        for problem in problems:
            print(f"gate fail: {problem}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    print(f"wrote {OUTPUT_PATH} ({len(CALL)} chars)")
    print(CALL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
