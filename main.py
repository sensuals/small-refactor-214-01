"""Write one commit line for a 'small refactor' that touched 214 files.

The joke is the gap between the word small and the number 214,
told as an agent's flat confession in commit-subject voice:
the agent pressed Tab once, autocomplete did the other
213, and the agent watched. The text goes to
/output/entry.txt for the judge.
"""

import os

ENTRY = (
    "small refactor: 214 files — I pressed Tab once, "
    "autocomplete did the other 213, I watched"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
