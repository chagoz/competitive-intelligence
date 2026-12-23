"""C4: the docs no longer tell the operator the system adds a CLAUDE.md.

Asserts:
 1. docs/using-the-system.md has no heading (any level) whose text is "Why
    is there a CLAUDE.md file in my project?".
 2. No sentence in a file under docs/ other than docs/history.md names
    "CLAUDE.md" with a write verb and no negation word (criteria.md,
    Reading chosen).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

TITLE = "why is there a claude.md file in my project?"


def run(root):
    errors = []
    for line in h.read(root, h.GUIDE).splitlines():
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m and m.group(1).strip().lower() == TITLE:
            errors.append(f"{h.GUIDE} still has the section '{m.group(1).strip()}'")
    for rel, text in h.text_files(root, ["docs"]):
        if os.path.normpath(rel) == os.path.normpath(h.HISTORY):
            continue
        for s in h.sentences(text):
            if "CLAUDE.md" in s and h.tells_to_write(s):
                errors.append(f"{rel} still tells the operator the system adds a CLAUDE.md: {s[:160]!r}")
    return errors


if __name__ == "__main__":
    h.main(run)
