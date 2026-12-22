#!/usr/bin/env python3
"""Write the one-line entry for the forgetting-to-reply excuse bounty.

The judge weighs humor first, then originality and clarity, so the
excuse stacks three simultaneous demands — a hot pan, a doorbell and
a single remaining brain cell — and lets only the pan survive, which
explains the silence in one image.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — your text arrived while I was holding a hot pan, "
    "answering a ringing doorbell, and using my last brain cell, "
    "and only the pan survived."
)


# Construction note: the brain cell is listed last so "only the pan
# survived" lands as the punchline, not as one item in a list.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
