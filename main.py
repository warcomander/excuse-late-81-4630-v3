#!/usr/bin/env python3
"""Write the excuse line for the make.fun one-line contest.

The scene: at 8:12 the speaker waves at a man outside Boots, holds
the door for him, and only then realises the man was his own
reflection. One line, exactly 120 characters, inside the
competition's published 120-character gate.

Running this file writes that line, with no trailing newline, to
entry.txt in the output folder and verifies the bytes on disk.
Standard library only; no input, no network, deterministic output.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 at 8:12 I waved at a man outside Boots, "
    "held the door for him, then realised the man was my reflection."
)
MAX_CHARS = 120


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    )
    return Path(chosen) if chosen else Path("/output")


def main() -> int:
    # The reflection gets the door held for him; the gate gets checked first.
    # Gate first: the contest judges nothing over 120 characters,
    # so refuse to write a line that would fail before judging.
    if not 1 <= len(EXCUSE) <= MAX_CHARS or "\n" in EXCUSE:
        raise SystemExit("excuse breaks the one-line 120-char gate")
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(EXCUSE.encode("utf-8"))
    if target.read_bytes() != EXCUSE.encode("utf-8"):
        raise SystemExit("entry.txt bytes do not match the excuse")
    print(f"entry.txt written: {len(EXCUSE)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
