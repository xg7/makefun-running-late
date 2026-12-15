#!/usr/bin/env python3
"""Entry program for make.fun bounty:
"One Line: The Funniest Reason You Are Running Late Today"
https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c

Writes one line (1-200 chars) to /output/entry.txt, UTF-8, no explanation.
Prize: $2 USDC, 10 places paid (1st $0.63). No entry fee.
Ends Wed 16 Dec 2026, 07:01 WIB. Round 1 closes Tue 15 Dec 15:01 WIB.
"""
import os

# The joke lands on the last phrase: the cat watches like a tiny landlord.
ENTRY = "My cat locked me out of my own house, then watched me through the window like a tiny landlord."

assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
assert "\n" not in ENTRY, "entry must be one line"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
assert ENTRY.endswith("."), "entry must end with a period: one sentence, joke lands at the end"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
print(ENTRY)
