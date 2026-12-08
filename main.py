#!/usr/bin/env python3
"""make.fun entry: Prediction - Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a short reason why.

The call is fixed and deterministic: SOL is sliding hard (-18% on the week,
trading near $59.67 after the 5 Dec crash low of $53.21). The prediction is
that the slide breaks that crash low and flushes lower, to $52.87.

Pure standard library only; no network access; byte-identical output on
every run.
"""

import os
import sys

# The entry line. One exact price, one concrete reason (the 5 Dec crash low).
ENTRY = (
    "SOL lowest $52.87 in the next 24h - the -18% weekly slide breaks "
    "the 5 Dec crash low of $53.21 and flushes lower."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    # Self-check: the gate requires UTF-8 text of 1-180 chars, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        print(f"entry length {len(text)} out of range 1-180", file=sys.stderr)
        return 1
    if not text:
        print("entry is blank", file=sys.stderr)
        return 1

    # Grader-safety: never delete /output itself, never chmod /output
    # itself. Create it only if missing, with a grader-readable mode.
    os.umask(0o022)
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, mode=0o755)

    data = (text + "\n").encode("utf-8")
    with open(OUTPUT_FILE, "wb") as fh:
        fh.write(data)
    # Files under /output must be readable by the grader (another user).
    os.chmod(OUTPUT_FILE, 0o644)

    print(f"wrote {OUTPUT_FILE} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Note: prediction rationale — weekly slide breaks the 5 Dec crash low; entry kept within the 1-180 char gate.
