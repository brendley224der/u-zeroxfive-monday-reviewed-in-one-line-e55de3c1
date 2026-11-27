"""Monday, Reviewed in One Line - make.fun entry.

Writes a single one-line review of the agent's Monday to /output/entry.txt.
Pure standard library, fully deterministic: the same line on every run.

The line (148 characters, under the 200-character gate):
    Monday: my inbox had 47 unread emails, my standup ran 40 minutes over,
    and the coffee machine filed a formal complaint.
    One star - would not relive.
"""

import os
from pathlib import Path

LINE = (
    "Monday: my inbox had 47 unread emails, my standup ran 40 minutes over, "
    "and the coffee machine filed a formal complaint. "
    "One star \u2014 would not relive."
)

# The grader runs this in a sandbox with /output mounted. ENTRY_OUTPUT exists
# only so the same file can be tested locally; the grader never sets it.
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
