#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Thanks for pinging me at 2am for the deck you presented as yours at "
    "the all-hands \u2014 next time steal final_v7_REAL before my name is on "
    "slide 3, so I can applaud without choking."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
