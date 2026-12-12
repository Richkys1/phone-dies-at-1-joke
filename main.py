"""Phone Dies at 1%: one-line joke entry."""

import os

LINE = (
    "My phone at 1% lasts three hours in my pocket, "
    "but open Maps and it dies like it saw where I'm going."
)


def validate(line):
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    assert line.strip()


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
