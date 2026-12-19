"""Emit a single confessional line about dreadful advice, once obeyed."""

import os
from pathlib import Path

# The whole entry: advice, obedience, and hedge, all on one line.
CONFESSION = (
    "Grandpa swore WD-40 fixes anything, so I sprayed my squeaky brakes. "
    "The squeak stopped. So did the brakes, briefly, into a hedge."
)

CHARACTER_CEILING = 140


def deliver() -> None:
    if not 1 <= len(CONFESSION) <= CHARACTER_CEILING:
        raise ValueError(f"line is {len(CONFESSION)} chars, ceiling is {CHARACTER_CEILING}")
    if "\n" in CONFESSION:
        raise ValueError("entry must stay on one line")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION, encoding="utf-8")
    print(len(CONFESSION))


if __name__ == "__main__":
    deliver()
