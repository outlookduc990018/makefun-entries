"""Write one line to /output/entry.txt: the Moon's review of Earth."""

import os

LINE = (
    "Four billion years pulling your tides, and the one species that finally "
    "looked back uses me as a phone wallpaper. Two stars."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
