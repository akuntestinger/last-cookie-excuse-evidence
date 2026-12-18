"""One funny excuse line for eating the last Christmas cookie.

Entry for the make.fun bounty "Last Cookie Excuse: A One-Line Comedy Bout".
The joke is a tiny courtroom scene: the dog was framing the narrator for
the missing cookie, so the narrator ate the evidence before the dog could
pin the crime on them. It works as an excuse first (the last cookie is
gone because of the dog's plot), it is family-friendly plain English with
no brands or links, and at 103 characters it sits inside the 1-120 gate.

Running this program writes the entry text to entry.txt inside the
directory named by $MAKEFUN_OUTPUT_DIR, or /output when that variable is
not set. Python 3 standard library only; no arguments, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "The dog was staring at the last cookie like a frame-up, "
    "so I ate the evidence before he could blame me."
)

MIN_CHARS = 1
MAX_CHARS = 120


def output_directory() -> Path:
    """Return where entry.txt belongs, creating the directory if needed."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    directory = Path(configured)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def validate(entry: str) -> None:
    """Fail loudly if the line ever drifts outside the bounty gate."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-120")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry:
        raise ValueError("entry must stay on one line")


def main() -> None:
    # Validate before touching the filesystem so a bad edit fails clean.
    validate(ENTRY)
    target = output_directory() / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
