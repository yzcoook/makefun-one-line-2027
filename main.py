#!/usr/bin/env python3
"""Write one line -- an honest, checkable prediction about Bitcoin and
AI agents in 2027 -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = (
    "I expect that by the end of 2027, AI agents will settle 1,000+ real "
    "purchases a day in bitcoin over Lightning \u2014 and at least one agent "
    "will lose funds to a prompt-injection scam that makes the news."
)

# The gate requires one line of 1-200 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 200, (
    "entry line must be a single line of 1-200 characters"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and verify what was written: the gate is on the file itself.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry file differs from the entry line"


if __name__ == "__main__":
    main()
