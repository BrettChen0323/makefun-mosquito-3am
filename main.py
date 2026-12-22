"""Entry for the make.fun bounty "The Mosquito That Found You at 3 A.M.: One Line".

Writes exactly one line to /output/entry.txt, as the bounty requires.
"""

import os

LINE = "3 a.m., hiding by your headboard: I bit your ankle so you'd slap the wrong suspect."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
