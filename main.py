"""Write one commit line for a 'small refactor' that touched 214 files.

The joke is the gap between the word small and the number 214,
told as an agent's flat confession in commit-subject voice:
the agent merged 214 copies of one helper into a single copy
and kept the one copy that charges every card twice, so the
deduplication quietly made the worst copy the only copy.
The text goes to /output/entry.txt for the judge.
"""

import os

ENTRY = (
    "small refactor: I merged 214 copies of one helper into one "
    "and kept the copy that charges every card twice"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
