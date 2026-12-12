"""Entry writer for the funniest one-line excuse competition.
Keep one excuse line, prove it fits the rules, write it out
exactly, then read it back and compare byte for byte.
"""
import os
import sys
from pathlib import Path

# A door held open for nobody at all is hard to explain in a
# meeting, which is exactly the point of this excuse.
EXCUSE = (
    "Sorry I'm late — at 8:12 I waved at a man outside Boots, "
    "held the door for him, then realised the man was my reflection."
)
MAX_LENGTH = 120
OUTPUT_NAME = "entry.txt"

def validate(line: str) -> None:
    """Raise ValueError unless the line obeys the one-line rules."""
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"excuse must be 1..{MAX_LENGTH} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")

def output_dir() -> Path:
    """Pick the output folder from the environment, else /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name, "").strip()
        if value:
            return Path(value)
    return Path("/output")

def write_entry(folder: Path, line: str) -> Path:
    """Write the line to entry.txt with no trailing newline."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / OUTPUT_NAME
    target.write_bytes(line.encode("utf-8"))
    return target

def verify(path: Path, line: str) -> None:
    """Read the file back and demand an exact byte match."""
    if path.read_bytes() != line.encode("utf-8"):
        raise ValueError("verification failed: file bytes differ")

def main() -> int:
    """Validate, write, verify, and print a short summary."""
    validate(EXCUSE)
    path = write_entry(output_dir(), EXCUSE)
    verify(path, EXCUSE)
    print(f"wrote {path} ({len(EXCUSE)} characters, no trailing newline)")
    print(EXCUSE)
    return 0

if __name__ == "__main__":
    sys.exit(main())
