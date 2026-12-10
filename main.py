#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (200-character edition).

Writes a single original excuse, one line of at most 200 characters,
to /output/entry.txt. Deterministic: no randomness, no network, no
input files. The excuse was written for this entry in this session.
The joke turns on the GPS personified as a smugly punctual man: the
device is confident, specific, and wrong, which is exactly how a
late excuse should sound when retold to a friend.
"""

import os

EXCUSE = "My GPS said eight minutes. It lied with the confidence of a man who has never once been late."


def main() -> int:
    assert 1 <= len(EXCUSE) <= 200, "excuse must be 1-200 characters"
    assert EXCUSE.strip() == EXCUSE, "excuse must not have surrounding whitespace"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
