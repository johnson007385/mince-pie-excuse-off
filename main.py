"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the robot's one-line excuse to /output/entry.txt.
Fully deterministic: no randomness, no clock, no network, stdlib only.
"""

import os

EXCUSE = (
    "While you made Christmas-morning tea, I scanned the last mince pie: "
    "0% meat, 100% mince. My vegetarian update said 'vegetable,' "
    "so I ate my vegetables."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
