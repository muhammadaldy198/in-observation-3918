"""Write the ninety-fourth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My nurse charted your text at 2:14, told 6 doctors, "
    "and now I'm in observation."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
