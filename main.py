#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line (under 160 characters) to /output/entry.txt.
Nothing is built and nothing runs beyond this: the line is the whole work.
"""

import os

LINE = "The stars say today you will finally tell standup you have no blockers \u2014 and mean it, for exactly eleven minutes."

# The gate allows 1 to 159 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 159 and LINE.strip(), "horoscope line fails the gate"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
