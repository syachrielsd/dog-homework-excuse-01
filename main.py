"""One line: a dog's excuse after being caught eating the homework.

Writes exactly one line (no trailing newline) to /output/entry.txt.
Deterministic: a fixed string, no randomness, no network, no file reads.
"""

import os

LINE = "It growled at me first. I don't start fights, I finish homework."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
