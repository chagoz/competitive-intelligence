"""C3 (b): a change to rules/ or to the root file starter-prompt.md needs rule
lines like any other operator text.

Runs <pr_root>/scripts/pr-context.py rules on planted event files. For
rules/operating-rules.md, rules/language-guidelines.md and starter-prompt.md,
each alone and each beside a scripts/ change: no rule line, an empty body and
a null body are red with a FAIL line saying no rule line was found; one valid
pass line is green; a fail line is red naming its id. A starter-prompt.md
below the root (tests/checks/sample/starter-prompt.md) alone is not operator
text: green with no rule line.

Run: python3 -I -B tests/tickets/operator-text-rule-lines/test_C3_b.py <pr_root>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

NEW_KINDS = {
    "rules/operating-rules.md": ["rules/operating-rules.md"],
    "rules/language-guidelines.md": ["rules/language-guidelines.md"],
    "starter-prompt.md": ["starter-prompt.md"],
}
NO_LINES = h.body_of("Rules checked against the writing card, all fine.")
ONE_PASS = h.body_of('M1 pass: "Digest ready: 3 stories this week."')
ONE_FAIL = h.body_of('M1 pass: "Digest ready: 3 stories this week."', 'U2 fail: "Smarter checks"')
NO_RULE = ["no", "rule line"]


def test(root):
    for kind, only in NEW_KINDS.items():
        for label, changed in ((kind, only), (f"{kind} with scripts/", h.NOT_OPERATOR + only)):
            h.expect_fail(root, f"{label} changed, no rule line", NO_LINES, changed, words=NO_RULE)
            h.expect_fail(root, f"{label} changed, empty body", "", changed, words=NO_RULE)
            h.expect_fail(root, f"{label} changed, null body", None, changed, keep_null=True, words=NO_RULE)
            h.expect_pass(root, f"{label} changed, one pass line", ONE_PASS, changed)
            h.expect_fail(root, f"{label} changed, a fail line", ONE_FAIL, changed, naming="U2")

    h.expect_pass(root, "a starter-prompt.md below the root only, no rule line", NO_LINES,
                  ["tests/checks/sample/starter-prompt.md"])


if __name__ == "__main__":
    h.main(test)
