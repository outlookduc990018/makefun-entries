"""Write one line to /output/entry.txt: a 2027 prediction on Bitcoin and AI agents."""

import os

LINE = (
    "By the end of 2027, I'd put about 60% on this: an AI agent runs its own "
    "Bitcoin treasury, paying for compute in sats, while Bitcoin itself closes "
    "the year below its 2025 high."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
