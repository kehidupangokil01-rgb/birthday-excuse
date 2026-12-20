#!/usr/bin/env python3
"""A belated-birthday excuse, saved as entry.txt for Maya."""

import os
from pathlib import Path

EXCUSE = "Maya, I remembered at 11:58pm, sprinted for flowers, and arrived holding a gas-station bouquet labeled 'CONGRATS ON THE BABY' — so I did celebrate your birth, just 34 years late."


def confess() -> Path:
    assert len(EXCUSE) <= 200, "late, but within the limit"
    party = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    party.mkdir(parents=True, exist_ok=True)
    card = party / "entry.txt"
    card.write_text(EXCUSE + "\n", encoding="utf-8")
    return card


if __name__ == "__main__":
    confess()
    print(EXCUSE)
