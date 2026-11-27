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
    # The sealed gate accepts 1-200 characters of non-blank UTF-8 text; fail
    # loudly instead of writing an entry the gate would refuse.
    if not LINE.strip() or not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line violates the 1-200 character gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    if OUTPUT_PATH.read_text(encoding="utf-8") != LINE:
        raise SystemExit("entry.txt does not match the entry line")


if __name__ == "__main__":
    main()
