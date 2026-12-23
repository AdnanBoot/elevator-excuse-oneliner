"""Elevator excuse entry: writes one first-person one-liner to /output/entry.txt.

Stdlib only. Deterministic: same line every run.
"""

import os

LINE = (
    "I stopped between floors because the man on 13 keeps jabbing my button "
    "like a doorbell, and I refuse to deliver him to a floor that does not exist."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
