#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — make.fun entry.

Writes one pitch line (<= 200 chars) for a completely useless everyday
invention: the Silent Alarm Clock. Prints it to stdout and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt locally).
"""

import os

PITCH = (
    "The Silent Alarm Clock: it wakes you without a sound, vibrating so "
    "gently you sleep straight through it \u2014 now with a snooze button "
    "that snoozes itself, and a battery that dies quietly."
)


def main() -> None:
    line = PITCH.strip()
    assert 1 <= len(line) <= 200, f"pitch must be 1-200 chars, got {len(line)}"
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
