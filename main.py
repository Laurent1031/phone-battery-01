"""Writes one 23-word line, inside the 25-word gate, to /output/entry.txt."""

import os

LINE = (
    "Three percent left, and you spent me on your ex's profile, "
    "47 open tabs, and a charger you call 'somewhere in this room.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
