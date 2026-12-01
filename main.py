"""Write one line of 1-200 UTF-8 characters with no trailing newline.

The destination is /output/entry.txt, overridden by $OUTPUT_PATH.
"""

import os
from pathlib import Path


ENTRY = "1%. Your alarm's set for 7. I'm dying at 6:59. Dress code for my funeral: unemployed."


def validate_entry(entry):
    if not 1 <= len(entry) <= 200:
        raise ValueError("Entry must contain 1-200 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line")


def main():
    validate_entry(ENTRY)

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
