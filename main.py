"""Write one line to /output/entry.txt: the expired-session notice, made to hurt."""

import os

LINE = (
    "You've been logged out for your security. Your unsaved work has been "
    "logged out permanently — please log in again; it won't be joining you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
