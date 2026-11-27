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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
