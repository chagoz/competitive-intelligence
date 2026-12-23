"""C3: M4's run-log-only list includes checks that passed.

The M18 part of this test (M18 naming CLAUDE.md and
templates/claude-md-reply-rule.md) is superseded by reply-rule-in-system,
which locks M18 pointing to skills/reply-rule instead.

Asserts: the M4 rule's line in rules/language-guidelines.md, Part 4 (its
run-log-only list), contains the word "passed".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def rule(lines, n):
    for i, l in enumerate(lines):
        if l.startswith(f"**M{n}."):
            out = [l]
            for m in lines[i + 1:]:
                if m.startswith("**M") or m.startswith("#"):
                    break
                out.append(m)
            return out
    return None


def run(root):
    errors = []
    part4 = h.section(h.read(root, h.LANG), "## PART 4", h.LANG)
    m4 = rule(part4, 4)
    if m4 is None:
        errors.append(f"{h.LANG}: Part 4 has no rule starting '**M4.'")
    elif not re.search(r"\bpassed\b", m4[0], re.I):
        errors.append(f"{h.LANG}: M4's run-log-only list does not include checks that passed ('passed')")
    return errors


if __name__ == "__main__":
    h.main(run)
