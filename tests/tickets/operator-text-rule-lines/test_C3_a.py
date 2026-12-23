"""C3 (a): a fail line blocks the merge however the rule id and the fail word
are joined.

Runs <pr_root>/scripts/pr-context.py rules on planted event files. With one
valid pass line in the body, each of these fail lines is red (exit 1) with a
FAIL line naming the rule id, for every kind of operator text:
`M8 - fail: x` (hyphen), `M8 – fail: x` (en dash), `M8 — fail: …` (em dash),
`U1 fails: "x"` (fails, not fail), and the same with a `- ` list marker.
Prose and quoted words still do not count: "Nothing fails here.", a pass line
whose quoted words hold `M8 - fail: x` or `U1 fails: "x"`, and a fail line
inside a code block leave the body green.

Run: python3 -I -B tests/tickets/operator-text-rule-lines/test_C3_a.py <pr_root>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PASS_LINE = 'M1 pass: "Digest ready: 3 stories this week."'

FAIL_FORMS = {
    "hyphen": ("M8", "M8 - fail: x"),
    "en dash": ("M8", "M8 \u2013 fail: x"),
    "em dash": ("M8", "M8 \u2014 fail: \u2026"),
    "fails with quotes": ("U1", 'U1 fails: "x"'),
    "hyphen in a list": ("M8", "- M8 - fail: we are pleased to share"),
    "en dash in a list": ("M8", "* M8 \u2013 fail: It has been noted that"),
    "fails in a list": ("U1", '- U1 fails: "Smarter checks"'),
}


def test(root):
    for kind, changed in h.OPERATOR_KINDS.items():
        for label, (rid, line) in FAIL_FORMS.items():
            h.expect_fail(root, f"{kind} changed, a pass line and a fail line ({label}: {line!r})",
                          h.body_of(PASS_LINE, line), changed, naming=rid)

    every = [p for ch in h.OPERATOR_KINDS.values() for p in ch]
    for label, (rid, line) in FAIL_FORMS.items():
        h.expect_fail(root, f"every kind changed, fail line after the pass line ({label})",
                      h.body_of(line, PASS_LINE), every, naming=rid)

    # prose and quoted words stay prose
    guards = {
        "prose saying nothing fails": h.body_of(PASS_LINE, "Nothing fails here."),
        "quoted hyphen fail line": h.body_of('M2 pass: "M8 - fail: x is the shape we warn about"'),
        "quoted fails line": h.body_of("M2 pass: \u201cU1 fails: x\u201d"),
        "fail lines in a code block": h.body_of(PASS_LINE, "```", "M8 - fail: x", 'U1 fails: "x"', "```"),
    }
    for label, body in guards.items():
        h.expect_pass(root, f"every kind changed, {label}", body, every)


if __name__ == "__main__":
    h.main(test)
