"""Entry for the make.fun bounty "The Mosquito That Found You at 3 A.M.: One Line".

Writes exactly one line (at most 100 characters, mosquito's point of view,
naming the time, the place in the room, and the bite spot) to /output/entry.txt.
"""

import os

LINE = "3 a.m., hiding by your headboard: I bit your ankle so you'd slap the wrong suspect."


def main() -> None:
    assert len(LINE) <= 100
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
