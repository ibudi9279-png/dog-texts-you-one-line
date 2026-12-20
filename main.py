#!/usr/bin/env python3
"""Writes one dog text message to $MAKEFUN_OUTPUT_DIR/entry.txt.

Candidate selection: drafted ~10 lines (see build-log.md), discarded the
first-thought field staples (shoe hostage, empty bowl, buried keys, cheese
ransom, 'back in five', squirrel, mailman). Kept the line where the dog
quietly manages the household system (resets the owner's alarm to an oddly
precise 5:47), a witness reacts (the cat sees it and says nothing, so the
cat is complicit), and a second consequence lands (owner and cat both work
for the dog now), closing on a concrete dog concern: walkies at dawn.
Lowercase 'hi.' keeps it reading like an actual text message.
"""
import os
import sys

ENTRY = (
    "hi. i moved your alarm to 5:47. the cat saw me do it and said "
    "nothing. you both work for me now. walkies at dawn."
)


def validate(text):
    if not text or not text.strip():
        return "blank entry"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > 160:
        return "entry exceeds 160 characters"
    if text != text.strip():
        return "entry must not have leading/trailing whitespace"
    return None


def main():
    problem = validate(ENTRY)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
