#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes one line of advice (1-120 UTF-8 characters), a single sentence
for someone starting fresh, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR). Python standard library only; fully deterministic.
"""

import os
import sys

ENTRY = (
    "Do one small thing today that your future self will thank you for, "
    "and let that be the whole plan."
)


def main() -> int:
    text = ENTRY.strip()
    if text != ENTRY:
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 120:
        print(f"entry is {len(text)} characters, must be 1-120", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters ({len(text.encode('utf-8'))} UTF-8 bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
