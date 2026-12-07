#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt. One line, at most 160 characters, per the gate.
"""

import os

LINE = (
    "This 'autonomous' agent replaced one worker and hired three humans "
    "to babysit it, approve its clicks, and apologise for the emails "
    "it sent to the CEO at 3am."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
