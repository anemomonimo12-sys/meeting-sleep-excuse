"""Write the meeting-sleep excuse entry.

Gate: /output/entry.txt must be a single UTF-8 line of 1-160 characters,
with no trailing newline. Note the length check counts characters, not
bytes: the em dash in LINE is one character but three UTF-8 bytes.
"""

import os

LINE = "Sorry — I closed my eyes for the vision statement and woke up in the action items."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
