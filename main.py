"""One-line out-of-office auto-reply entry.

Writes the single reply line to /output/entry.txt, exactly as the
competition gate expects: UTF-8 text, 1-200 characters, one line.
"""

import os

LINE = (
    "Out of office until Monday. "
    "I saw your email coming, panicked, and left the country."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
