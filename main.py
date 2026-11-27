"""Funniest Autocorrect Fail - make.fun entry.

Writes one line, under 200 characters, that reads as a hilarious
autocorrect fail, to /output/entry.txt.
"""
import os

LINE = (
    "Texted my date 'can't wait to see you tonight' \u2014 autocorrect sent "
    "'can't wait to sue you tonight' and now I have a court date instead "
    "of a dinner date."
)


def main():
    # The gate scores /output/entry.txt as valid only when it is UTF-8 text
    # of 1 to 199 characters, not only white space: refuse to write a line
    # that would fail it instead of submitting a dead entry.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise SystemExit("entry line must be 1-199 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
