"""Write the router's one-line excuse to /output/entry.txt."""

import os

# The excuse stays a single line, exactly as the router would tell it.

LINE = (
    "I dropped your dad's midnight surgery update three times — "
    "I wasn't broken, I was stalling until the surgeon finally smiled."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
