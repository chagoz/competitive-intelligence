"""C6: a rule line that names no real writing rule fails the rule-lines check.

Runs `python3 -I -B scripts/pr-context.py rules <event file> <changed file>`
from <pr_root>, no GITHUB_OUTPUT set, on invented pull request texts. The
changed list holds skills/weekly-digest/SKILL.md (operator text) unless said.
A real rule id is one rules/language-guidelines.md defines (criteria.md):
a bold `**<id>.` at the start of a line (M1 to M18, U1 to U3), or the title
of one of its headings, such as `Sentence shape`; an id listing several ids
with commas is real when each is.
Asserts (PASS/FAIL read from output lines starting with that word):
 1. Guard: language-guidelines.md defines M8, U1 and U3 and has a `Sentence
    shape` heading.
 2. Red (exit 1, a FAIL line holding the unknown id, no PASS line):
    `looks good pass: "..."`; `M99 pass: "..."`; `- U7 pass: "..."`;
    `M8 pass` beside `M99 pass`; `M8, M99 pass: "..."`.
 3. Green (exit 0, a PASS line, no FAIL line): `M8 pass: "..."`; `- U3 pass:
    "..."`; `` `M1` pass: "..." ``; `Sentence shape pass: "..."`; `M8, U1
    pass: "..."`; `m8 pass: "..."` (case aside).
 4. Green: `looks good pass: "..."` when only scripts/ files changed.
Exit 0 pass, 1 fail.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

GUIDE = "rules/language-guidelines.md"
OPERATOR = ["skills/weekly-digest/SKILL.md"]
WORDS = '"Your Groundline digest is ready."'


def body(*lines):
    return "\r\n".join(["Ticket: none", "", "Rewords the Groundline result line.", ""] + list(lines)
                       + ["", "Checked on the Groundline example pages."])


_n = [0]


def run_rules(root, scratch, text, changed):
    _n[0] += 1
    ev = h.write(os.path.join(scratch, f"event{_n[0]}.json"), json.dumps({
        "action": "edited", "number": 4243,
        "pull_request": {"number": 4243, "title": "Reword the result line", "body": text,
                         "head": {"sha": "d" * 40, "ref": "build/result-line"}, "base": {"ref": "main"}},
        "repository": {"full_name": "example/archive"}}))
    ch = h.write(os.path.join(scratch, f"changed{_n[0]}.txt"), "".join(p + "\n" for p in changed))
    return h.run(root, h.PR_CONTEXT, ["rules", ev, ch])


def starting(out, word):
    return [l.strip() for l in (out or "").splitlines() if l.strip().startswith(word)]


def red(root, scratch, label, text, naming, changed=OPERATOR):
    code, out = run_rules(root, scratch, text, changed)
    fails = starting(out, "FAIL")
    if code != 1 or not fails or starting(out, "PASS"):
        return [f"{label}: expected exit 1 with a FAIL line and no PASS line, got exit {code}: {h.tail(out, 4)}"]
    if not any(naming.lower() in l.lower() for l in fails):
        return [f"{label}: red, but no FAIL line names {naming!r}: {fails}"]
    return []


def green(root, scratch, label, text, changed=OPERATOR):
    code, out = run_rules(root, scratch, text, changed)
    if code != 0 or not starting(out, "PASS") or starting(out, "FAIL"):
        return [f"{label}: expected exit 0 with a PASS line and no FAIL line, got exit {code}: {h.tail(out, 4)}"]
    return []


def test(root, scratch):
    guide = h.read(root, GUIDE)
    for rid in ("M8", "U1", "U3"):
        if not re.search(r"(?m)^\*\*%s\." % rid, guide):
            raise h.Fail(f"{GUIDE} does not define {rid} (no line starting **{rid}.)")
    if not re.search(r"(?m)^#{1,6}\s+Sentence shape\s*$", guide):
        raise h.Fail(f"{GUIDE} has no 'Sentence shape' heading")
    errors = []
    errors += red(root, scratch, "an id that is no rule ('looks good')", body(f"looks good pass: {WORDS}"), "looks good")
    errors += red(root, scratch, "an unknown rule number (M99)", body(f"M99 pass: {WORDS}"), "M99")
    errors += red(root, scratch, "an unknown U rule in a list (U7)", body(f"- U7 pass: {WORDS}"), "U7")
    errors += red(root, scratch, "a real rule line beside an unknown one",
                  body(f"M8 pass: {WORDS}", f"M99 pass: {WORDS}"), "M99")
    errors += red(root, scratch, "a joint id holding an unknown rule (M8, M99)", body(f"M8, M99 pass: {WORDS}"), "M99")
    errors += green(root, scratch, "M8", body(f"M8 pass: {WORDS}"))
    errors += green(root, scratch, "U3 in a list", body(f"- U3 pass: {WORDS}"))
    errors += green(root, scratch, "a backticked M1", body(f"`M1` pass: {WORDS}"))
    errors += green(root, scratch, "a heading id (Sentence shape)", body(f"Sentence shape pass: {WORDS}"))
    errors += green(root, scratch, "a joint id (M8, U1)", body(f"M8, U1 pass: {WORDS}"))
    errors += green(root, scratch, "a lower-case id (m8)", body(f"m8 pass: {WORDS}"))
    errors += green(root, scratch, "'looks good' with only scripts/ changed", body(f"looks good pass: {WORDS}"),
                    changed=["scripts/check-words.py"])
    return errors


if __name__ == "__main__":
    h.main(test)
