"""C19 (S13): the 💬 intent question. After it is skipped twice the run
stops asking, keeps the default and says so once; the settings never change
without the operator's yes. The rule does not depend on Slack post records,
which no step writes; it may count the asks in the run record or the
Evidence Registry.

Reads <pr_root>/templates/slack-message-template.md and
<pr_root>/skills/weekly-digest/SKILL.md:
- no sentence in either names a "post record" with the question, the
  intent, "asked" or "not yet chosen";
- no sentence in either has the run remove "not yet chosen" or write the
  intent setting on its own: "remove"/"removes"/"clears"/"drops" with
  "not yet chosen", unless the sentence asks for the operator ("yes",
  "confirm", "says so", "agrees");
- in the template, one paragraph or line about the question ("intent",
  "💬" or "this question") holds all of: a sentence with a skip ("skip")
  and twice ("twice", "two", "2", "second"), stopping ("stop", "no longer
  ask", "not ask", "does not come back", "retire", "drops the question",
  "never asks"), the default
  ("default"), and saying so once ("says so", "say so", "tells", "one
  line", "once", "note");
- in SKILL.md, one paragraph or line about the 💬 intent holds a sentence
  with a skip and twice, and stopping or the default.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

ABOUT = re.compile(r"intent|💬|this question|the question")
SKIP = re.compile(r"skip")
TWICE = re.compile(r"\btwice\b|\btwo\b|\b2\b|second")
STOP = re.compile(r"\bstop|no longer ask|not ask|does not come back|doesn't come back|retire|drops the question|never asks|stops asking|asks no more|no more ask")
DEFAULT = re.compile(r"default")
SAYS = re.compile(r"says so|say so|\btells?\b|one line|\bonce\b|\bnote\b|\bnotes\b")
YES = re.compile(r"\byes\b|confirm|says so|agrees|operator's answer|operator picks")
REMOVE = re.compile(r"\b(remove|removes|removed|clear|clears|cleared|drop|drops|dropped|replace|replaces)\b")


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def units(text):
    out = [" ".join(p.split()).lower() for p in re.split(r"\n\s*\n", text)]
    out += [" ".join(l.split()).lower() for l in text.splitlines()]
    return out


def sentences(s):
    return [x.lower() for x in re.split(r"(?<=[.!?])\s+", " ".join(s.split()))]


def skipped_twice(u):
    return any(SKIP.search(x) and TWICE.search(x) for x in sentences(u))


def main():
    if len(sys.argv) != 2:
        print("usage: test_C19.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        sl = read(root, "templates/slack-message-template.md")
        skill = read(root, "skills/weekly-digest/SKILL.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    for name, text in (("slack-message-template.md", sl), ("SKILL.md", skill)):
        for s in sentences(text):
            if "post record" in s and re.search(r"question|intent|asked|not yet chosen", s):
                errors.append(f"{name} still counts the intent question in Slack post records: '{s[:160]}'")
            if "not yet chosen" in s and REMOVE.search(s) and not YES.search(s):
                errors.append(f"{name} still changes the intent setting without the operator's yes: '{s[:160]}'")
    if not any(ABOUT.search(u) and skipped_twice(u) and STOP.search(u)
               and DEFAULT.search(u) and SAYS.search(u) for u in units(sl)):
        errors.append("slack-message-template.md does not say that after two skips the run stops asking, keeps the default and says so once")
    if not any(re.search(r"intent|💬", u) and skipped_twice(u)
               and (STOP.search(u) or DEFAULT.search(u)) for u in units(skill)):
        errors.append("SKILL.md does not say the 💬 intent question stops after it is skipped twice")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
