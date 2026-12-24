"""Write the entry text (104 of 160 characters allowed)."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late: my GPS said 12 minutes, my coffee said sit down, and unfortunately coffee has seniority."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
