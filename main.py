"""make.fun entry: the funniest text your dog would send you.

Writes the single-line entry to /output/entry.txt and verifies it.
"""

import os
from pathlib import Path

ENTRY = "Left the dead pigeon on the porch untouched. It's still warm, so you have until five."
MAX_ENTRY_LENGTH = 160
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    assert text == text.strip(), "entry must not have leading or trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_ENTRY_LENGTH, "entry length is out of range"
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry does not match ENTRY"
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
