"""Write the two-hundred-fifty-fourth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My IT guy read your text at ticket 404, told support, "
    "and now I'm unresolved."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
