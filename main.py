"""Emit one excuse, delivered by an elevator with social ambitions."""

import os
from pathlib import Path


EXCUSE = (
    "I left early, so my elevator celebrated by stopping at every floor "
    "twice and introducing me to neighbours I have avoided for years."
)


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # One floor, one line: the excuse must never spill onto a second.
    assert "\n" not in EXCUSE and len(EXCUSE) <= 160
    destination().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
