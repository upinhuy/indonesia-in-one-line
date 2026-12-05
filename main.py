"""Indonesia in One Line — entry program.

Writes a single original line promoting Indonesia to the world
to /output/entry.txt, per the make.fun bounty contract
(program/v1, python3.13, no network, no external files, no secrets).

The line is a first-person moment: sunrise over Mount Bromo's sea of
clouds, then mie goreng for a dollar from a street cart, closed with
a direct call to book the flight. It is validated here against the
gate before being written: UTF-8 text, 1-280 characters, exactly one
line, not only whitespace, and no trailing newline.
"""

import os

ENTRY = (
    "I watched the sun rise over Mount Bromo's sea of clouds, "
    "then ate mie goreng for a dollar from a street cart \u2014 "
    "Indonesia, book the flight before I tell everyone else."
)

MAX_CHARS = 280


def validate(entry: str) -> None:
    """Enforce the gate contract on the entry line."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
