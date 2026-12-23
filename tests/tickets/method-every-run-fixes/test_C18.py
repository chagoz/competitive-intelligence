"""C18 (S18): SKILL.md no longer forbids telling the operator how the
closing lines were drawn; it says it in one line after the fact, as
language-guidelines M14 says.

Reads <pr_root>/skills/weekly-digest/SKILL.md:
- no sentence names the closing lines with "drawn" or "how" and a ban
  ("no note", "no line", "never", "not", "nothing");
- a sentence names the closing lines ("closing line") with "one line" and
  "after the fact" or "M14".
Reads <pr_root>/rules/language-guidelines.md: the M14 line still names
closing lines and "one line after the fact".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

BAN = re.compile(r"\bno note\b|\bno line\b|\bnever\b|\bnot\b|\bnothing\b|n't")


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def sentences(s):
    return [x.lower() for x in re.split(r"(?<=[.!?])\s+", " ".join(s.split()))]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C18.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        skill = read(root, "skills/weekly-digest/SKILL.md")
        lg = read(root, "rules/language-guidelines.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    sents = sentences(skill)
    for s in sents:
        if "closing line" in s and re.search(r"\bdrawn\b|\bhow\b", s) and BAN.search(s):
            # the ban must sit in the clause about the closing lines
            for clause in re.split(r"[,:;]", s):
                if "closing line" in clause and re.search(r"\bdrawn\b|\bhow\b", clause) and BAN.search(clause):
                    errors.append(f"SKILL.md still forbids a note on how the closing lines were drawn: '{s[-160:]}'")
                    break
    if not any("closing line" in s and "one line" in s and ("after the fact" in s or "m14" in s) for s in sents):
        errors.append("SKILL.md does not say how the closing lines were drawn is told in one line after the fact (M14)")
    m14 = [l.lower() for l in lg.splitlines() if "closing line" in l.lower() and "one line after the fact" in l.lower()]
    if not m14:
        errors.append("language-guidelines.md no longer says closing lines are said in one line after the fact (M14)")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
