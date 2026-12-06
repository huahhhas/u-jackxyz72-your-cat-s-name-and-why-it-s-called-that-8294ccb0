"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line to /output/entry.txt: the cat's name and the
real reason behind it. The gate requires 1-280 UTF-8 characters.
"""

import os

LINE = (
    "Chairman Meow \u2014 because the first thing he did on arrival was "
    "knock my laptop off the table and sit in its warm spot, and he has "
    "chaired every meeting since, usually asleep."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 280, f"line is {len(line)} chars, over the 280 limit"
    assert len(line) >= 1, "line must not be empty"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
