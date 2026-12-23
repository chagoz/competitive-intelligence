"""C17 (S17): in the digest, a direct competitor whose signal already leads
Three things shows in Competitor pulse only its other news, or a line such
as "Nothing else this week"; the picked signal is not repeated there.

Reads <pr_root>/templates/digest-template-structure.md and
<pr_root>/rules/language-guidelines.md. In each, one paragraph or one line
(a list item) states the rule:
- it names "pulse" and "three things";
- it names the company's other news ("other", "rest of", "anything else");
- it names the empty line ("nothing else" or "nothing more", any wording
  after it);
- it keeps the picked signal out: "only ... other", or "repeat", "again",
  "twice", "once", "left out", "leaves out", "not shown", "without".
Reads those two files, rules/analysis-rules.md and
skills/weekly-digest/SKILL.md: no sentence that names "pulse" and "three
things" asks for the signal in both ("also", "again", "as well", "both",
"repeat") without a negation ("not", "never", "no", "n't", "nothing else").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

OTHER = re.compile(r"\bother\b|\brest of\b|\banything else\b")
EMPTY_LINE = re.compile(r"nothing (else|more)")
KEEP_OUT = re.compile(r"\bonly\b.*\bother\b|repeat|\bagain\b|\btwice\b|\bonce\b|left out|leaves out|not shown|\bwithout\b")
BOTH = re.compile(r"\b(also|again|as well|both|repeat\w*)\b")
NEG = re.compile(r"\b(not|never|no)\b|n't|nothing else")


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def units(text):
    out = [" ".join(p.split()).lower() for p in re.split(r"\n\s*\n", text)]
    out += [" ".join(l.split()).lower() for l in text.splitlines()]
    return out


def sentences(s):
    return [x.lower() for x in re.split(r"(?<=[.!?])\s+", " ".join(s.split()))]


def states_rule(u):
    return ("pulse" in u and "three things" in u and OTHER.search(u)
            and EMPTY_LINE.search(u) and KEEP_OUT.search(u))


def main():
    if len(sys.argv) != 2:
        print("usage: test_C17.py <pr_root>")
        return 1
    root = sys.argv[1]
    files = {}
    try:
        for rel in ("templates/digest-template-structure.md", "rules/language-guidelines.md",
                    "rules/analysis-rules.md", "skills/weekly-digest/SKILL.md"):
            files[rel] = read(root, rel)
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    for rel in ("templates/digest-template-structure.md", "rules/language-guidelines.md"):
        if not any(states_rule(u) for u in units(files[rel])):
            errors.append(f"{rel} does not say a direct competitor already in Three things shows only its other news in Competitor pulse, or a 'Nothing else this week' line")
    for rel, text in files.items():
        for s in sentences(text):
            if "pulse" in s and "three things" in s and BOTH.search(s) and not NEG.search(s):
                errors.append(f"{rel} still puts the picked signal in both Three things and the pulse entry: '{s[:160]}'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
