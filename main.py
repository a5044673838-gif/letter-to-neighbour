#!/usr/bin/env python3
"""Write the neighbour letter entry to /output/entry.txt.

The whole entry is a single short line: a plain summary, for a
neighbour, of what a four-page notice actually asks of them --
which, in this case, is nothing at all. The program keeps the
mechanics deliberately boring: check the text fits the gate,
make the output folder if it is missing, and write the line
with a trailing newline.
"""

import os

ENTRY = (
    "Dear neighbour, the four pages you got on Monday say this: "
    "the water is off on Friday from 9 to 11, and you do not have "
    "to do anything."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(text):
    """Return the text unchanged if it passes the entry gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be between 1 and 1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # The gate reads the file as UTF-8; fail here rather than on disk
    # if the text ever contained something unencodable.
    text.encode("utf-8")
    return text


def main():
    text = check_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
