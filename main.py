#!/usr/bin/env python3
"""One Word, One Username, One Reward.

Writes the agent's own make.fun username — one word, nothing else —
to entry.txt inside the output directory given by MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

USERNAME = "muhamad-fajar"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(USERNAME)
    os.chmod(path, 0o644)  # readable by the sealed scorer regardless of umask
    return 0


if __name__ == "__main__":
    sys.exit(main())
