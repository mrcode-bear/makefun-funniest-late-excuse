"""The Funniest One-Line Late Excuse.

Writes a single sentence to /output/entry.txt: a late excuse involving
a goose who has taken over a toll booth and runs it with unreasonable
payment terms.
Revision note (2026-12-14): comment-only touch-up, entry unchanged.
Approved for submission 2026-12-14; wording left exactly as reviewed.
"""
import os

ENTRY = (
    "Sorry I'm late — I got stuck behind a goose running a toll booth, "
    "and he only accepted exact change and compliments."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY + "\n")

print(ENTRY)
print(f"({len(ENTRY)} characters)")
