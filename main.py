"""Rapid BTC Call Sprint entry.

Writes one deterministic line (1-160 characters) to /output/entry.txt.
Stdlib only, no network, no randomness.
"""
import os

ENTRY = (
    "BTC wicks to $40,000 by Dec 7: the lost $46k floor is now supply, "
    "and no real bid appears until leveraged longs are flushed before the Fed on Dec 9."
)

# Gate: 1 to 160 characters, not only whitespace, single line.
assert 1 <= len(ENTRY) <= 160
assert ENTRY.strip() and "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY + "\n")
