#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

The text is "Relief Rally, Not a Turn": a tight Bitcoin outlook in English: where BTC stands now, the few drivers that matter into the end of 2026, and one Christmas Day price call with a range and a stated confidence, 1-800 characters. 771 characters, inside the
competition gate of 1-800 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Bitcoin trades near $47,000 on 7 December, up 7% in a day after slumping to $40,953 over the weekend, its lowest since January 2024. The bounce is a relief rally, not a turn: BTC is down 38% in thirty days and 48% on the year.

Three drivers decide the next eighteen days. First, spot ETF flows: redemptions have outrun creations for weeks, and a turn in flows is the fastest sign of a bottom. Second, year-end liquidity: thin December books amplify moves both ways, so a $44,000 test is as plausible as a $50,000 squeeze. Third, the encryption story: if it fades, the fear premium unwinds fast; if it hardens, sellers return.

Call: $49,000 on Christmas Day, range $43,000–$54,000, confidence 40%. Wrong if BTC closes a day below $42,000 or weekly ETF outflows top $1bn."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
