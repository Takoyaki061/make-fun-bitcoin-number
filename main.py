#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price plus one sentence of reasoning.
Stdlib only, no network, deterministic.
"""

import os

CALL = (
    "Bitcoin $46,100 at 00:00 UTC on 8 December 2026: short-covering after "
    "the $40,833 flush retraces 38% of the $18,900 crash, stalling at the "
    "$46,000 breakdown shelf."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL)
    print(f"wrote {len(CALL)} chars to {path}")


if __name__ == "__main__":
    main()
