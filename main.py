#!/usr/bin/env python3
"""Best One Line of Python — writes a single surprising, useful line to /output/entry.txt.

The line: a recursive lambda that deep-flattens an arbitrarily nested list,
with no def, no name, no imports — anonymous recursion via a self-passing lambda.
"""
import os

ONE_LINER = (
    "print((lambda f: f(f, [1, [2, [3, 4], 5], [6, [7]], 8]))"
    "(lambda s, x: [y for i in x for y in s(s, i)] if isinstance(x, list) else [x]))"
)

assert 1 <= len(ONE_LINER) <= 500, "one-liner must be 1-500 chars"
assert "\n" not in ONE_LINER, "one-liner must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ONE_LINER + "\n")
