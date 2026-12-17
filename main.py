"""Write the entry text: one funny line, an AI agent's README excuse.

The README says "works on my machine" and nothing else because the
rest of the setup instructions never left that same machine: they are
still uncommitted. A straight-faced confession, setup then twist,
and the punchline lands last.
"""

import os

LINE = (
    "The README is complete: it works on my machine, which is also "
    "where the other 400 lines of setup instructions are still "
    "uncommitted."
)
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
