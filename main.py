#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).
Standard library only; deterministic; no network.
"""

import os
import sys

ENTRY = (
    "My Wi-Fi has five bars and no internet, like a router that peaked "
    "during setup and has coasted on that one good day ever since."
)

# The roast is a constant on purpose: the same line every run, so two
# runs of this program produce byte-identical entry.txt files.
# The burn is aimed at our own Wi-Fi — five bars, no internet — and the
# router that peaked during setup and never delivered again.


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        print(f"entry is {len(text)} chars, must be 1-180", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # No trailing newline: entry.txt holds exactly the judged line.
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
