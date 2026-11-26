#!/usr/bin/env python3
"""Entry for The Robot Vacuum's Funniest Excuse (make.fun program/v1).

The program writes a single hand-written excuse line to
/output/entry.txt: a robot vacuum explaining why it missed a spot.
Standard library only; the same bytes on every run.

The line is the rubric winner of eight hand-written candidates,
scored on surprise, vacuum-world specificity (pet hair, the spot
itself) and the vacuum's own voice: a machine making peace with
failure instead of blaming its sensors.
"""

from pathlib import Path

EXCUSE = "That spot unionized with the pet hair. I wasn't about to cross a picket line."
DESTINATION = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(EXCUSE) <= 120:
        raise ValueError(f"excuse is {len(EXCUSE)} characters; gate is 1-120")
    if "\n" in EXCUSE:
        raise ValueError("excuse must be one line")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
