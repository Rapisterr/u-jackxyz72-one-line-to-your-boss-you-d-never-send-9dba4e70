"""One line to your boss you'd never send.

Writes the entry line to /output/entry.txt as UTF-8 and prints it.
The gate requires 1-200 characters; this line names one exact moment:
the late-night "quick question" that was anything but.
"""

import os

LINE = (
    "Your 11:47 p.m. quick question had 14 bullet points, "
    "a 9 a.m. deadline, and the subject line no rush."
)


def main():
    # Gate check first, so a bad edit fails loudly instead of writing
    # an out-of-spec entry file.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, gate is 1-200")
    if "\n" in LINE:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
