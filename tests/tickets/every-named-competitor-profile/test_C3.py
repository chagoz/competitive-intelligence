"""C3: the write pass builds the full profile of every competitor the edition
names, with no gate, then a few more starter profiles, group 1 first.

Reads <pr_root>/skills/weekly-digest/SKILL.md and
<pr_root>/skills/competitor-profile-setup/SKILL.md:
- Phase 2 of the weekly digest (from "## Phase 2" to the next "## " heading)
  has a paragraph opening with the bold title
  `**Missing profiles are built by the run.**` (up to the next bold-titled
  paragraph, heading or rule). It names `competitor-profile-setup`, says
  "up to 3" and "group 1" (case aside), and holds no "?": profile work is
  never asked.
- competitor-profile-setup's "## Route first" (up to the next "## " heading)
  has a bullet ("- ") holding "competitor list" and "no gate" or "without the
  gate" (case aside): a competitor already on the list, built by a run or a
  starter the operator asks to update, is set up with no gate.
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
        errors.append(f"{h.SKILL} has no '## Phase 2' section")
    else:
        para = h.bold_paragraph(phase2, TITLE)
        if para is None:
            errors.append(f"Phase 2 of {h.SKILL} has no paragraph opening with {TITLE}")
        else:
            low = para.lower()
            if "competitor-profile-setup" not in para:
                errors.append("the Missing profiles paragraph does not name competitor-profile-setup, whose method "
                              "builds the full profile")
            if "up to 3" not in low:
                errors.append("the Missing profiles paragraph does not say 'up to 3' more starter profiles are "
                              "completed")
            if "group 1" not in low:
                errors.append("the Missing profiles paragraph does not say group 1 comes first")
            if "?" in para:
                errors.append("the Missing profiles paragraph holds a '?': profile work is done by the run and "
                              "never asked")
    setup = h.read(root, h.SETUP)
    route = h.section(setup, r"^## Route first\b", r"^## ")
    if route is None:
        errors.append(f"{h.SETUP} has no '## Route first' section")
    else:
        hit = [l for l in route.splitlines() if l.lstrip().startswith("- ")
               and "competitor list" in l.lower() and ("no gate" in l.lower() or "without the gate" in l.lower())]
        if not hit:
            errors.append(f"Route first in {h.SETUP} has no bullet for a competitor already on the competitor list "
                          "that says it runs with no gate ('competitor list' and 'no gate' or 'without the gate')")
    return errors


if __name__ == "__main__":
    h.main(run)
