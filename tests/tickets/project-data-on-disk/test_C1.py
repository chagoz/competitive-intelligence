"""C1: each skill that runs a script on data files states the project-data rule once,
and no method text lets a run skip a script because the data lives in the Claude project.

Reads, under <pr_root>:
- The four skills that run a script on data files (check-data.py,
  migrate-profiles.py, read-profiles.py, render-profiles.py, archive-data.py):
  skills/weekly-digest/SKILL.md, skills/monthly-reality-check/SKILL.md,
  skills/competitor-profile-setup/SKILL.md, skills/competitive-mission/SKILL.md.
  Each holds exactly one paragraph that opens with the bold lead
  `**Data in the Claude project.**` (the rule paragraph: that line up to the
  next blank line). Case aside, the rule paragraph holds "local working
  folder", "copy", "back through the project", "not on disk" and "never
  skipped".
- Every skills/*/SKILL.md, rules/*.md, docs/data-contract.md and
  templates/read-layer-adapters.md: outside a rule paragraph, no sentence
  that names the setup ("claude project", "on disk" or "project tool") also
  holds a skip phrase ("skip", "cannot run", "can't run", "cannot be run",
  "not run", "by reading", "by their headings", "keep the old page",
  "not publish"), after "never skip..." is taken out of the sentence. The
  words "not on disk in this session" appear nowhere in those files.
Exit 0 pass, 1 fail.
"""
import glob
import os
import re
import sys

SKILLS = ["weekly-digest", "monthly-reality-check", "competitor-profile-setup", "competitive-mission"]
LEAD = "**Data in the Claude project.**"
NEED = ["local working folder", "copy", "back through the project", "not on disk", "never skipped"]
SETUP = re.compile(r"claude project|on disk|project tool", re.I)
SKIP = re.compile(r"skip|cannot run|can't run|cannot be run|not run|by reading|by their headings|keep the old page|not publish", re.I)
NEVER = re.compile(r"never\s+(?:be\s+)?skip\w*", re.I)


def paragraphs(text):
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


def sentences(p):
    return [s for s in re.split(r"(?<=[.!?:;])\s+|\n", p) if s.strip()]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C1.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    errs = []
    for sk in SKILLS:
        path = os.path.join(root, "skills", sk, "SKILL.md")
        try:
            text = open(path, encoding="utf-8").read()
        except OSError as e:
            errs.append(f"- cannot read skills/{sk}/SKILL.md: {e}")
            continue
        rule = [p for p in paragraphs(text) if p.lstrip().startswith(LEAD)]
        if len(rule) != 1:
            errs.append(f"- skills/{sk}/SKILL.md has {len(rule)} paragraphs opening with '{LEAD}', not exactly 1")
            continue
        low = rule[0].lower()
        for w in NEED:
            if w not in low:
                errs.append(f"- skills/{sk}/SKILL.md: the '{LEAD}' paragraph lacks '{w}'")
    files = sorted(glob.glob(os.path.join(root, "skills", "*", "SKILL.md")))
    files += sorted(glob.glob(os.path.join(root, "rules", "*.md")))
    files += [os.path.join(root, "docs", "data-contract.md"), os.path.join(root, "templates", "read-layer-adapters.md")]
    for path in files:
        rel = os.path.relpath(path, root)
        try:
            text = open(path, encoding="utf-8").read()
        except OSError as e:
            errs.append(f"- cannot read {rel}: {e}")
            continue
        if "not on disk in this session" in text.lower():
            errs.append(f"- {rel} holds 'not on disk in this session'")
        for p in paragraphs(text):
            if p.lstrip().startswith(LEAD):
                continue
            for s in sentences(p):
                t = NEVER.sub("", s)
                if SETUP.search(t) and SKIP.search(t):
                    errs.append(f"- {rel}: a sentence lets a run skip a script on project-stored data: {s.strip()[:160]}")
    if errs:
        print("FAIL")
        print("\n".join(errs))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
