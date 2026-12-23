"""C3 (S03): the Details line means "reply details for the readout"
everywhere, never a link to the run record.

Reads, under <pr_root>:
- templates/operator-message-blocks.md, the section "## 4. Details line" (up
  to the next "## " heading or "---"): it must not hold "link to the run
  record", "link to the run log" or "[link"; it must name a reply with
  "details" (a sentence with "repl" and "details").
- rules/language-guidelines.md, the M6 rule (from "**M6." to the next
  "**M" rule): it must not describe the Details line as a link to the run
  record or log, and it must name the reply ("repl" and "details" in one
  sentence).
- skills/weekly-digest/SKILL.md still ends the sheet on a Details line
  that asks for a reply "details".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

LINK = [r"link to the run (record|log)", r"\[link", r"details line links", r"linked from (one|the) details line"]


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def names_reply(s):
    return any("repl" in x and "details" in x for x in re.split(r"(?<=[.!?])\s+", s))


def main():
    if len(sys.argv) != 2:
        print("usage: test_C3.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        blocks = read(root, "templates/operator-message-blocks.md")
        lg = read(root, "rules/language-guidelines.md")
        skill = read(root, "skills/weekly-digest/SKILL.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    m = re.search(r"(?ms)^## 4\. Details line\s*\n(.*?)(?=^## |^---)", blocks)
    if not m:
        errors.append("templates/operator-message-blocks.md has no '## 4. Details line' section")
    else:
        sec = " ".join(m.group(1).split()).lower()
        for pat in LINK:
            if re.search(pat, sec):
                errors.append(f"operator-message-blocks.md Details line still describes a link: /{pat}/")
        if not names_reply(sec):
            errors.append("operator-message-blocks.md Details line does not say the operator replies \"details\"")
    m = re.search(r"(?ms)^\*\*M6\..*?(?=^\*\*M\d|^---|\Z)", lg)
    if not m:
        errors.append("rules/language-guidelines.md has no M6 rule")
    else:
        sec = " ".join(m.group(0).split()).lower()
        for pat in LINK:
            if re.search(pat, sec):
                errors.append(f"language-guidelines.md M6 still describes the Details line as a link: /{pat}/")
        if re.search(r"run (log|record), reached from (one|the) details line", sec):
            errors.append("language-guidelines.md M6 still says the run log is reached from the Details line")
        if not names_reply(sec):
            errors.append("language-guidelines.md M6 does not say the Details line asks for a reply \"details\"")
    if not re.search(r'^Details: reply "?details"?', skill, re.M | re.I):
        errors.append("SKILL.md Step 9 no longer ends on 'Details: reply \"details\" ...'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
