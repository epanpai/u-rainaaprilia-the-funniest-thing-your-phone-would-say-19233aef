#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes one line (107 characters) to /output/entry.txt, in the phone's
own voice: turned face-down at dinner to perform presence, then
checked under the table like a secret affair. One clear idea, a turn
that lands on the last word, and a habit every phone owner recognises.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: one line, 107 characters. The setup is a real, specific
# phone habit (face-down at dinner = "I'm present"); the turn reframes
# the under-the-table check as an affair, which is exactly how it
# looks from the phone's side of the tablecloth. Short enough to
# repeat to a friend the same day, and it survives a second read.
ENTRY = (
    "You turn me face-down at dinner to look present, then check me "
    "under the table like we're having an affair."
)


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-200 characters,
    # not only whitespace, a single line.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"entry is {len(text)} characters, over the 200 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if text != ENTRY:
        print("entry text drifted from the chosen line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
