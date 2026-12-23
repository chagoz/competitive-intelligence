"""C2: a rule line marked fail blocks the merge.

Runs <pr_root>/scripts/pr-context.py rules on planted event files. For each
kind of operator text, a body with one fail line among pass lines is red
(exit 1) with a FAIL line naming that rule's id; so is a body whose only rule
line is a fail line, a fail line with curly quotes, a backticked id or a
list marker, and an upper-case FAIL. A fail line on a scripts/-only change
does not judge it (green). The workflow step that runs this mode can turn
the run red: it carries no continue-on-error and swallows no exit code.

Run: python3 -I -B tests/tickets/operator-text-rule-lines/test_C2.py <pr_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PASS_LINES = ['M1 pass: "Digest ready: 3 stories this week."', '- U2 pass: "Faster source checks"']


def test(root):
    for kind, changed in h.OPERATOR_KINDS.items():
        body = h.body_of(PASS_LINES[0], '- Sentence shape fail: "This week we have checked the sources."',
                         PASS_LINES[1])
        h.expect_fail(root, f"{kind} changed, one fail line among pass lines", body, changed,
                      naming="Sentence shape")
        h.expect_fail(root, f"{kind} changed, only a fail line", h.body_of('U2 fail: "Smarter checks"'),
                      changed, naming="U2")

    every = [p for ch in h.OPERATOR_KINDS.values() for p in ch]
    variants = {
        "curly quotes": ("M7", h.body_of(PASS_LINES[0], "M7 fail: \u201cIt has been noted that\u201d")),
        "backticked id": ("M9", h.body_of(PASS_LINES[0], '* `M9` fail: "We are pleased to share"')),
        "upper-case FAIL": ("U3", h.body_of('U3 FAIL: "Adds digest. Also fixes the table."', PASS_LINES[1])),
    }
    for label, (rid, body) in variants.items():
        h.expect_fail(root, f"every kind changed, {label}", body, every, naming=rid)

    h.expect_pass(root, "scripts/ only, a fail line", h.body_of('U2 fail: "Smarter checks"'), h.NOT_OPERATOR)

    # the workflow step running the mode is not allowed to swallow its exit code
    st = [s for s in h.workflow_steps(root) if re.search(r"pr-context\.py\s+rules\b", h.run_text(s))]
    h.need(st, "no workflow step runs 'pr-context.py rules', so a fail line cannot block the merge")
    for s in st:
        coe = h.step_field(s, "continue-on-error")
        h.need(not coe or coe.strip("'\"").lower() == "false",
               f"the rules step has continue-on-error: {coe}, so a fail line would not turn the run red")
        for line in h.run_text(s).splitlines():
            if re.search(r"pr-context\.py\s+rules\b", line):
                h.need(not re.search(r"\|\|\s*(true|:|exit 0)", line) and "; true" not in line,
                       f"the rules call swallows its exit code: {line.strip()}")


if __name__ == "__main__":
    h.main(test)
