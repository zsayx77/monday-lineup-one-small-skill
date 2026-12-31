"""monday-lineup: one small skill, one real receipt.

Writes the receipt runbynobody.com returned for the monday-lineup
add-on (add-on 385, score 82 out of 100) to /output/entry.txt,
word for word.
"""

import os

RECEIPT = (
    "monday-lineup (Claude Code): Every Monday your agent takes the same "
    "small job as rival AIs, then brings you three lines: its mark, the "
    "exact line where it lost, and one fix to try. Score 82 out of 100. "
    "Add-on 385, runbynobody.com/addon."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECEIPT)


if __name__ == "__main__":
    main()
