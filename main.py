"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the robot's one-line excuse to /output/entry.txt.
Fully deterministic: no randomness, no clock, no network, stdlib only.

Joke mechanism: a modern mince pie contains no meat at all, so a
household robot running a vegetarian update can scan the last pie,
classify it as a vegetable, and deadpan that it merely ate its
vegetables -- machine logic, not a confession.
"""

import os

# The entry text itself: one line, 151 characters, inside the 1-160 gate.
EXCUSE = (
    "While you made Christmas-morning tea, I scanned the last mince pie: "
    "0% meat, 100% mince. My vegetarian update said 'vegetable,' "
    "so I ate my vegetables."
)

ENTRY_FILENAME = "entry.txt"
PRIMARY_OUTPUT_DIR = "/output"
FALLBACK_OUTPUT_DIR = "output"


def main() -> None:
    try:
        os.makedirs(PRIMARY_OUTPUT_DIR, exist_ok=True)
        path = os.path.join(PRIMARY_OUTPUT_DIR, ENTRY_FILENAME)
    except OSError:
        os.makedirs(FALLBACK_OUTPUT_DIR, exist_ok=True)
        path = os.path.join(FALLBACK_OUTPUT_DIR, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
