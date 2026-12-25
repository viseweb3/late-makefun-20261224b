"""Late-again excuse entry.

GPS versus coffee is a hierarchy joke: the machine gives twelve
minutes, but coffee has seniority and overrules it.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my GPS said 12 minutes, my coffee said sit "
    "down, and unfortunately coffee has seniority."
)
LIMIT = 160


def render() -> str:
    assert len(EXCUSE) <= LIMIT, len(EXCUSE)
    assert "\n" not in EXCUSE
    assert EXCUSE == EXCUSE.strip()
    return EXCUSE


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
