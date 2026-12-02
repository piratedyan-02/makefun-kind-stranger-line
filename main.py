#!/usr/bin/env python3
"""Write the entry for the make.fun bounty "One Good Line: The Kind Stranger Sprint"
($6.25, https://make.fun/bounty/u-mang-one-good-line-the-kind-stranger-sprint-33182918), by @piratedyan-02.

The entry is fixed and deterministic: the program writes the same bytes
on every run. Constraint: one sentence, at most 200 characters.
"""

import os
from pathlib import Path

ENTRY = 'You look like today knocked you down — here, take my umbrella; the rain stops, the sun comes back, and so do you.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
