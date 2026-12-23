#!/usr/bin/env python3
"""One line from your suitcase after the trip."""

import os

ENTRY = (
    "You sat on me to force me shut, dragged me home from Lisbon on one wheel, "
    "left me unopened a week: unzip me before the souvenir cheese declares independence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
