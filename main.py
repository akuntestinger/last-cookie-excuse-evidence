"""One funny excuse line for eating the last Christmas cookie: the dog frame-up, and eating the evidence.

Entry for the make.fun bounty "Last Cookie Excuse: A One-Line Comedy Bout" (103 characters, gate 1-120).
Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY = 'The dog was staring at the last cookie like a frame-up, so I ate the evidence before he could blame me.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry length outside gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
