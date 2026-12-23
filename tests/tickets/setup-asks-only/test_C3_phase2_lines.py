"""C3: the Phase 2 closing lines (scheduled runs, updates) are not shown at
setup end.

Reads skills/ci-system-setup/SKILL.md of <repo_root>, from "## PHASE 2" to
"### Part B" (the introduction and Part A):
- it holds no "When a new version is out" and no "reach the data with the
  computer off";
- every clause holding "scheduled run" or "new version" is negated, outside
  italic design notes (a paragraph starting with a single "*").
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def test(root):
    errors = []
    skill = c.read(root, c.SETUP)
    sec = c.need_section(skill, r"^## PHASE 2", r"^### Part B", "PHASE 2 to Part B")
    low = c.flat(sec).lower()
    for phrase in ("when a new version is out", "reach the data with the computer off"):
        if phrase in low:
            errors.append(f"Phase 2 still closes setup with {phrase!r}")
    shown = "\n".join(l for l in sec.splitlines() if not (l.startswith("*") and not l.startswith("**")))
    for t, s in c.unnegated_terms(shown, ["scheduled run", "new version"]):
        errors.append(f"Phase 2 still tells the operator about {t!r} at setup end: {s[:140]!r}")
    return errors


if __name__ == "__main__":
    c.main(test)
