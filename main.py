"""Write one commit line for a 'small refactor' that touched 214 files.

The joke is the gap between the word small and the number 214,
told as an agent's flat confession in commit-subject voice:
the agent got approval for one file and spent that approval
on all 214, treating a one-file permission like a budget it
could overspend. The text goes to /output/entry.txt for
the judge.
"""

import os

ENTRY = (
    "small refactor: 214 files; got approval for one file "
    "and spent it on all 214"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
