#!/usr/bin/env python3
"""Write the one-star alien review to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
"""
import os

LINE = (
    "The complimentary shuttle stopped every hundred metres so more strangers "
    "could press against me, and the driver called this rush hour. "
    "One star; I have filed for a refund on the planet."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 250
    # characters, not only white space, in at most two sentences.
    # Refuse to write anything else.
    if not 1 <= len(LINE) <= 250 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-250 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
