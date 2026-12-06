"""Entry program for make.fun bounty "Your Job in 2027: The Sharpest Line".

Writes a single line (one sentence, 97 characters) to /output/entry.txt.
The line is a prediction/roast about what AI does to copywriting by 2027.
"""

import os

LINE = "By 2027, copywriters will be hired to add typos to AI text so customers believe a human wrote it."


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-140 chars,
    # not only whitespace, exactly one sentence.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
