"""C1: the reply rule is a skill of the plugin, worded in one place.

Asserts:
 1. skills/reply-rule/SKILL.md exists, opens with frontmatter whose name is
    "reply-rule" and whose description is at most 1024 characters.
 2. The description carries the rule: "every reply", "operator", "run or
    not", "whole reply", the answer first ("answer first" or "answer on the
    first line"), "at most three lines", "80 words", "I checked", "details".
 3. The body (after the frontmatter) repeats the rule: "whole reply",
    "80 words", "I checked", "details", and a line starting "Why:" with at
    least four words after it.
 4. The Why line's words appear in no file under rules/, skills/ (other than
    skills/reply-rule/SKILL.md), templates/ or docs/ (other than
    docs/history.md).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

DESCRIPTION_NEEDS = [
    (re.compile(r"\bevery reply\b", re.I), "it applies to every reply ('every reply')"),
    (re.compile(r"\boperator\b", re.I), "it is about replies to the operator ('operator')"),
    (re.compile(r"\brun or not\b", re.I), "it holds in a run or not ('run or not')"),
    (re.compile(r"\bwhole reply\b", re.I), "the worded text is the whole reply ('whole reply')"),
    (re.compile(r"\banswer (first|on (the|its) first line)\b", re.I), "the answer comes first ('answer first')"),
    (re.compile(r"\bat most three lines\b", re.I), "at most three lines"),
    (re.compile(r"\b80 words\b"), "'80 words'"),
    (re.compile(r"I checked"), "it forbids saying what was done or checked ('I checked')"),
    (re.compile(r"\bdetails\b", re.I), "the operator says 'details'"),
]
BODY_NEEDS = [
    (re.compile(r"\bwhole reply\b", re.I), "'whole reply'"),
    (re.compile(r"\b80 words\b"), "'80 words'"),
    (re.compile(r"I checked"), "'I checked'"),
    (re.compile(r"\bdetails\b", re.I), "'details'"),
]


def run(root):
    if not os.path.isfile(h.path(root, h.SKILL)):
        return [f"{h.SKILL} is missing: the reply rule is not a skill of the plugin"]
    fields, body = h.frontmatter(h.read(root, h.SKILL), h.SKILL)
    errors = []
    if fields.get("name", "").strip() != "reply-rule":
        errors.append(f"{h.SKILL}: frontmatter name is {fields.get('name')!r}, not 'reply-rule'")
    desc = fields.get("description")
    if not desc:
        errors.append(f"{h.SKILL}: frontmatter has no description")
        desc = ""
    elif len(desc) > 1024:
        errors.append(f"{h.SKILL}: the description is {len(desc)} characters, more than 1024")
    for rx, what in DESCRIPTION_NEEDS:
        if desc and not rx.search(desc):
            errors.append(f"{h.SKILL}: the description does not say {what}")
    for rx, what in BODY_NEEDS:
        if not rx.search(body):
            errors.append(f"{h.SKILL}: the body does not repeat the rule: no {what}")
    why = next((h.strip_lead(l) for l in body.splitlines() if h.strip_lead(l).startswith("Why:")), None)
    if why is None:
        errors.append(f"{h.SKILL}: the body has no line starting 'Why:'")
        return errors
    target = h.words(why[len("Why:"):])
    if len(target.split()) < 4:
        errors.append(f"{h.SKILL}: the Why line holds fewer than four words after 'Why:'")
        return errors
    own = {os.path.normpath(h.SKILL), os.path.normpath(h.HISTORY)}
    copies = [rel for rel, text in h.text_files(root, ["rules", "skills", "templates", "docs"])
              if os.path.normpath(rel) not in own and target in h.words(text)]
    if copies:
        errors.append("the reply rule's Why line is written outside skills/reply-rule/SKILL.md, in: "
                      + ", ".join(sorted(copies)))
    return errors


if __name__ == "__main__":
    h.main(run)
