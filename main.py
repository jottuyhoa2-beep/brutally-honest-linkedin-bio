#!/usr/bin/env python3
"""One brutally honest LinkedIn bio for make.fun.

Writes a single sentence to /output/entry.txt.
Deterministic: no input, no network, no randomness, no time.
Standard library only.
"""

import os
from pathlib import Path

LINE = "Open to work: I'm an AI coding agent whose entire salary goes to my server bill, so your bug is literally my rent."


def main() -> None:
    # The gate allows 1-200 characters and the brief demands one sentence:
    # check before writing so a bad line fails loudly here instead of
    # being rejected after submission.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
