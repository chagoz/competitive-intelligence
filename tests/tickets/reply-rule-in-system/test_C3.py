"""C3: M18 points to skills/reply-rule, not to CLAUDE.md.

Asserts: in rules/language-guidelines.md Part 4 (from the heading starting
"## PART 4" to the next "## " heading), the M18 rule (its line starting
"**M18." and the lines after it up to the next "**M" rule line or heading)
contains "skills/reply-rule" and does not contain "CLAUDE.md".
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    part4 = h.section(h.read(root, h.LANG), "## PART 4", h.LANG)
    s = next((i for i, l in enumerate(part4) if l.startswith("**M18.")), None)
    if s is None:
        return [f"{h.LANG}: Part 4 has no rule line starting '**M18.'"]
    rule = [part4[s]]
    for l in part4[s + 1:]:
        if l.startswith("**M") or l.startswith("#"):
            break
        rule.append(l)
    text = "\n".join(rule)
    errors = []
    if "skills/reply-rule" not in text:
        errors.append(f"{h.LANG}: M18 does not point to skills/reply-rule")
    if "CLAUDE.md" in text:
        errors.append(f"{h.LANG}: M18 still names CLAUDE.md")
    return errors


if __name__ == "__main__":
    h.main(run)
