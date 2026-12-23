"""C4: the operator is told after, in one line, and only when a profile was
created or completed.

Reads <pr_root>/skills/weekly-digest/SKILL.md. In Phase 2 (from
"## Phase 2" to the next "## " heading), the paragraph opening with
`**Missing profiles are built by the run.**` (up to the next bold-titled
paragraph, heading or rule):
- holds an italic line (a whole line, *...* or _..._, not bold) with the
  placeholder `[n]` and the word "profile" (case aside): the one line the
  operator sees. The exact sentence is not locked.
- says the line is left out when no profile was created or completed
  ("left out" or "no line", case aside).
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

TITLE = "**Missing profiles are built by the run.**"


def run(root, scratch):
    errors = []
    skill = h.read(root, h.SKILL)
    phase2 = h.section(skill, r"^## Phase 2\b", r"^## ")
    if phase2 is None:
        return [f"{h.SKILL} has no '## Phase 2' section"]
    para = h.bold_paragraph(phase2, TITLE)
    if para is None:
        return [f"Phase 2 of {h.SKILL} has no paragraph opening with {TITLE}"]
    if not [l for l in h.italic_lines(para) if "[n]" in l and "profile" in l.lower()]:
        errors.append("the Missing profiles paragraph shows no italic one-line template holding [n] and the word "
                      "'profile' for the line the operator sees after the run")
    low = para.lower()
    if "left out" not in low and "no line" not in low:
        errors.append("the Missing profiles paragraph does not say the line is left out when no profile was created "
                      "or completed ('left out' or 'no line')")
    return errors


if __name__ == "__main__":
    h.main(run)
