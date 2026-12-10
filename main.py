"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes a single one-line joke about a phone dying at 1% battery
to /output/entry.txt. Python 3.13, standard library only.
"""

import os

LINE = 'At 11:47pm in Terminal 3, my iPhone hit 1% mid-text to Maya, and I typed my last goodbye one letter per second. It died on "I love y".'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back verification: the gate requires 1-140 chars of UTF-8 text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the chosen line"
    assert 1 <= len(written) <= 140, "entry.txt outside 1-140 char gate"


if __name__ == "__main__":
    main()
