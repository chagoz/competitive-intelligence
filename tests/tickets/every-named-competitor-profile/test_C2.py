"""C2: a starter profile is written for each listed competitor with no profile,
in the research pass, in the shape the profile template defines.

Reads <pr_root>/templates/competitor-profile-template.md and
<pr_root>/skills/weekly-digest/SKILL.md:
- the template has a section headed exactly `## Starter profile` (up to the
  next `## ` heading) that names the fields Name and Group, says they come
  from the competitor list ("competitor list"), names the website ("website"),
  says nothing is invented (a word starting "invent"), and holds an italic
  line (*...* or _..._, not bold) with a quoted request ("..." or curly
  quotes) the operator can type, the quoted part holding "update". The exact
  wording is not locked: it goes through a plain-language review.
- SKILL.md's Step 7 (from "### Step 7" to the next "### " heading), the
  research pass's write plan, mentions `NO PROFILE` and `Starter profile`.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

QUOTED = re.compile(r'"([^"]+)"|\u201c([^\u201d]+)\u201d')


def run(root, scratch):
    errors = []
    tpl = h.read(root, h.TEMPLATE)
    sec = h.section(tpl, r"^## Starter profile\s*$", r"^## ")
    if sec is None:
        errors.append(f"{h.TEMPLATE} has no section headed exactly '## Starter profile'")
    else:
        low = sec.lower()
        for word, why in [("name", "the field Name"), ("group", "the field Group"),
                          ("competitor list", "that Name and Group come from the competitor list"),
                          ("website", "the website the list gives"), ("invent", "that nothing is invented")]:
            if word not in low:
                errors.append(f"the Starter profile section of {h.TEMPLATE} does not name {why} ('{word}')")
        asks = [l for l in h.italic_lines(sec)
                if any("update" in (a or b).lower() for a, b in QUOTED.findall(l))]
        if not asks:
            errors.append(f"the Starter profile section of {h.TEMPLATE} has no italic line holding a quoted "
                          "request with \"update\" that tells the operator how to ask for a full update")
    skill = h.read(root, h.SKILL)
    step7 = h.section(skill, r"^### Step 7\b", r"^#{1,3} ")
    if step7 is None:
        errors.append(f"{h.SKILL} has no '### Step 7' section")
    else:
        for word in ["NO PROFILE", "Starter profile"]:
            if word not in step7:
                errors.append(f"Step 7 of {h.SKILL} (the write plan) does not mention '{word}': the plan writes a "
                              "starter profile for each competitor on the NO PROFILE line")
    return errors


if __name__ == "__main__":
    h.main(run)
