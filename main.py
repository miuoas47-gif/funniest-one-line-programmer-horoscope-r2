#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Prints exactly one line: a programmer horoscope for Aries.
Deterministic: no randomness, no time, no network, no file reads.
"""

LINE = (
    "Aries: your code will compile on the first try today \u2014 "
    "which is exactly how you'll know something is deeply, silently wrong."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
