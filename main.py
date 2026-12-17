"""They Still Haven't Replied — a midnight text from your pillow.

Why this line works, beat by beat:

1. "I'm memory foam." The pillow introduces itself by material,
   which quietly loads the pun: this is the one pillow that is
   professionally obliged to remember things.
2. "I remember the 2:47 a.m. text you deleted, rewrote, and sent
   anyway." A specific, shamefully recognisable observation. The
   three verbs escalate — restraint, effort, surrender — and only
   the thing your head was resting on could have witnessed it.
3. "They still haven't replied." The wound, stated flatly.
4. "I have." The twist and the tenderness in two words: the pillow
   is texting you right now, and the person you wanted has not.
   Loyalty wins, and the closing period is the snap.

The gate is validated before anything is written, so a careless
edit to LINE fails loudly here instead of silently scoring zero.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I'm memory foam. I remember the 2:47 a.m. text you deleted, "
    "rewrote, and sent anyway. They still haven't replied. I have."
)

MAX_CHARS = 140


def validate(line: str) -> list[str]:
    """Return every way `line` breaks the gate; empty means valid."""
    problems = []
    if not line.strip():
        problems.append("line is empty or only white space")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters; gate allows at most {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line, with no line breaks")
    if line != line.strip():
        problems.append("line has leading or trailing white space")
    if not line.endswith("."):
        problems.append("line must end with a period")
    return problems


def main() -> None:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        raise SystemExit(1)

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"characters: {len(LINE)}/{MAX_CHARS} | words: {len(LINE.split())} | gate: PASS")


if __name__ == "__main__":
    main()
