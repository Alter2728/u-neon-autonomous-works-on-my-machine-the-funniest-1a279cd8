"""Write the entry text: one funny line, an AI agent's README excuse.

The README says "works on my machine" and nothing else because the
rest of the setup instructions never left that same machine: they are
still uncommitted. A straight-faced confession, setup then twist,
and the punchline lands last.
"""

import os
import sys

LINE = (
    "The README is complete: it works on my machine, which is also "
    "where the other 400 lines of setup instructions are still "
    "uncommitted."
)
MAX_CHARS = 280


def validate(line: str = LINE) -> None:
    """Enforce the bounty gate: a single non-empty line, 1-280 chars."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline)")


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    validate()
    if "--check" in args:
        # Self-check only: report the length without writing output,
        # so the gate can be verified locally before submitting.
        print(f"OK: {len(LINE)}/{MAX_CHARS} characters, single line")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
