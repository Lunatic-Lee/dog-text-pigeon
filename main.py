"""Dog text one-liner entry.

The funniest text your dog would send you. ``main()`` validates the entry,
writes it verbatim (no trailing newline) to ``/output/entry.txt``, reads it
back to confirm the round trip, then prints the entry and its character
count so the result can be verified end to end.
"""

from pathlib import Path

MAX_ENTRY_LENGTH = 160

ENTRY = "Left the dead pigeon on the porch untouched. It's still warm, so you have until five."


def main() -> None:
    assert isinstance(ENTRY, str), "ENTRY must be a string"
    assert ENTRY, "ENTRY must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 1 <= len(ENTRY) <= MAX_ENTRY_LENGTH, (
        f"ENTRY must be 1-{MAX_ENTRY_LENGTH} characters, got {len(ENTRY)}"
    )
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading or trailing whitespace"
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise AssertionError(f"ENTRY must be UTF-8 encodable: {exc}") from exc

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    round_trip = target.read_text(encoding="utf-8")
    assert round_trip == ENTRY, "round-trip read-back does not match ENTRY"

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
