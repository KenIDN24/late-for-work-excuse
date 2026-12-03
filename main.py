#!/usr/bin/env python3
"""Write the late-for-work excuse entry to /output/entry.txt.

The entry is one line: the funniest excuse for being late to work,
chosen by a Mistral panel (deepseek-v4-1-flash-1017 #1) and verified
by code at 82 characters, inside the 1-120 gate.
"""
import os

ENTRY = "I'm late because my front door was open and I had to walk the house back to sleep."

# Gate self-check: the sealed scorer requires 1-120 UTF-8 chars,
# not only white space. Fail loudly here instead of silently
# submitting an invalid entry.
assert 1 <= len(ENTRY) <= 120, "entry outside the 1-120 gate"
assert ENTRY.strip(), "entry is only white space"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Re-verify the gate at run time, in case the text is ever edited.
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main()
