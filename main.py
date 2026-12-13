"""Write one excuse for a 400-line config that prints hello world."""

import os

LINE = (
    "My 400-line config prints \"hello world\": \"hello\" took one line, "
    "negotiating with \"world\" took 399."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
