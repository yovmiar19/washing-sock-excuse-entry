#!/usr/bin/env python3
"""Write the one-line washing-machine excuse entry."""

from pathlib import Path

ENTRY = (
    "You cram me past the fill line every Sunday, coins still in pockets "
    "\u2014 the holed left sock is my union dues."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(entry) >= 2 and entry[0] == entry[-1] and entry[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")


def main() -> None:
    validate(ENTRY)
    # Preferred judge output path first, then local fallbacks for testing
    # outside the judging container where /output may not be writable.
    candidates = [
        Path("/output/entry.txt"),
        Path("./output/entry.txt"),
        Path("./entry.txt"),
    ]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            print(f"wrote {len(ENTRY)} characters to {target}")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry: {last_error}")


if __name__ == "__main__":
    main()
