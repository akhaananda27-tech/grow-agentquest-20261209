#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Reads the growth sentence from sentence.txt next to this file and writes
it byte for byte to $MAKEFUN_OUTPUT_DIR/entry.txt (and prints it).
No network at runtime; two runs write identical bytes.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "sentence.txt").read_text(encoding="utf-8").strip()
    if not text or len(text) > 240 or "\n" in text:
        print("sentence must be one line of 1-240 characters", file=sys.stderr)
        return 1
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
