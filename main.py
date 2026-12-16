"""Tiny holiday entry: writes the holiday to /output/entry.txt.

The celebration needs only a staircase, a snack, and a royal wave.
"""

import os

ENTRY = (
    "Stair Landing Picnic Day: claim the middle step with a snack, "
    "wave at passersby like royalty, and defend your tiny country."
)


def main() -> None:
    # The gate accepts 1 to 140 characters; this entry stays inside it.
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
