"""C1 (a): a change to operator text (CHANGELOG.md, README.md, skills/,
templates/, docs/) fails when the pull request text holds no rule lines.

Runs <pr_root>/scripts/pr-context.py rules on planted event files and
changed-file lists. For each kind of file: no rule line is red (exit 1, a
FAIL line saying no rule line was found), all pass lines are green (exit 0,
PASS). A null body is red. A scripts/-only change is green with no lines and
with a null body. Curly quotes, backticked ids, list markers, ids with
spaces or a comma, and upper-case PASS all count as rule lines. Near misses
count as none: `M1 pass` without quoted words, empty quotes, a line with no
rule id.

Run: python3 -I -B tests/tickets/operator-text-rule-lines/test_C1_a.py <pr_root>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ALL_PASS = h.body_of(
    'M1 pass: "Digest ready: 3 stories this week."',
    '- U2 pass: "Faster source checks"',
    '* Sentence shape pass: "Each story opens with what changed."',
)
NO_LINES = h.body_of("Rules checked against the writing card, all fine.")
NEAR_MISS = h.body_of(
    "M1 pass",
    "- U2 pass: Faster source checks",
    'M3 pass: ""',
    'pass: "Digest ready: 3 stories this week."',
    "All rules pass.",
)
NO_RULE = ["no", "rule line"]


def test(root):
    for kind, changed in h.OPERATOR_KINDS.items():
        h.expect_fail(root, f"{kind} changed, no rule line", NO_LINES, changed, words=NO_RULE)
        h.expect_fail(root, f"{kind} changed, empty body", "", changed, words=NO_RULE)
        h.expect_fail(root, f"{kind} changed, null body", None, changed, keep_null=True, words=NO_RULE)
        h.expect_fail(root, f"{kind} changed, near-miss lines only", NEAR_MISS, changed, words=NO_RULE)
        h.expect_pass(root, f"{kind} changed, all pass lines", ALL_PASS, changed)
        # operator text among other changes still needs the lines
        h.expect_fail(root, f"{kind} changed with scripts/, no rule line", NO_LINES,
                      h.NOT_OPERATOR + changed, words=NO_RULE)
        h.expect_pass(root, f"{kind} changed with scripts/, all pass lines", ALL_PASS, h.NOT_OPERATOR + changed)

    # no operator text: green whatever the body
    h.expect_pass(root, "scripts/ only, no rule line", NO_LINES, h.NOT_OPERATOR)
    h.expect_pass(root, "scripts/ only, null body", None, h.NOT_OPERATOR, keep_null=True)
    h.expect_pass(root, "a README.md below the root only, no rule line", NO_LINES,
                  ["scripts/README.md", "tests/checks/README.md"])

    every = [p for ch in h.OPERATOR_KINDS.values() for p in ch]
    variants = {
        "curly quotes": h.body_of("M1 pass: \u201cDigest ready: 3 stories this week.\u201d"),
        "backticked id": h.body_of('`M1` pass: "Digest ready: 3 stories this week."'),
        "backticked id in a list": h.body_of('- `Sentence shape` pass: "Each story opens with what changed."'),
        "id with a comma": h.body_of('M8, U1 pass: "Faster source checks"'),
        "upper-case PASS": h.body_of('M1 PASS: "Digest ready: 3 stories this week."'),
        "one rule line among near misses": h.body_of("M1 pass", 'U2 pass: "Faster source checks"'),
    }
    for label, body in variants.items():
        h.expect_pass(root, f"every kind changed, {label}", body, every)


if __name__ == "__main__":
    h.main(test)
