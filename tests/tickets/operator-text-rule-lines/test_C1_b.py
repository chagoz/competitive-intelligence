"""C1 (b): the automatic checks run the rule-line check on every build pull
request, so a missing rule line makes the "checks" run red; docs/checks.md
lists it.

Reads <pr_root>/.github/workflows/checks.yml as text. A step runs
`python3 base/scripts/pr-context.py rules` (main's copy) with the event path
($GITHUB_EVENT_PATH or github.event_path) and changed.txt, after the step
that writes changed.txt. Its if: (if any) is not limited to pushes or to
test-writer pull requests and reads no PR text; the body never reaches the
shell. docs/checks.md has a line naming the rule-line check.

Run: python3 -I -B tests/tickets/operator-text-rule-lines/test_C1_b.py <pr_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PR_TEXT = re.compile(r"github\.event\.pull_request\.(body|title|head\.ref|labels)|github\.head_ref")


def test(root):
    steps = h.workflow_steps(root)
    writes = [i for i, s in enumerate(steps) if re.search(r"pr-context\.py\s+files\b.*changed\.txt", h.run_text(s))]
    h.need(writes, "no workflow step writes changed.txt with 'pr-context.py files'")
    rules = [i for i, s in enumerate(steps) if re.search(r"pr-context\.py\s+rules\b", h.run_text(s))]
    h.need(rules, "no workflow step runs 'pr-context.py rules'")
    good = []
    problems = []
    for i in rules:
        s = steps[i]
        call = [l for l in h.run_text(s).splitlines() if re.search(r"pr-context\.py\s+rules\b", l)]
        line = call[0]
        why = []
        if not re.search(r"python3?\s+(\./)?base/scripts/pr-context\.py\s+rules\b", line):
            why.append("does not run main's copy, base/scripts/pr-context.py")
        if not re.search(r"\$\{?GITHUB_EVENT_PATH\}?|\$\{\{\s*github\.event_path\s*\}\}", line):
            why.append("does not pass the event path")
        if "changed.txt" not in line:
            why.append("does not pass changed.txt")
        if i < writes[0]:
            why.append("runs before changed.txt is written")
        cond = (h.step_field(s, "if") or "").replace('"', "'")
        if re.search(r"event_name\s*==\s*'push'", cond):
            why.append(f"runs only on pushes (if: {cond})")
        if re.search(r"tests_pr\s*==\s*'true'", cond):
            why.append(f"runs only on test-writer pull requests (if: {cond})")
        if re.search(r"event_name\s*!=\s*'pull_request_target'", cond):
            why.append(f"skipped on pull requests (if: {cond})")
        if PR_TEXT.search(cond):
            why.append(f"its if: reads PR text (if: {cond})")
        if PR_TEXT.search(s):
            why.append("pastes PR text into the step")
        (problems if why else good).append(f"step {i + 1}: " + "; ".join(why) if why else i)
    h.need(good, "no usable rules step: " + " | ".join(problems))

    path = os.path.join(root, h.CHECKS_DOC)
    h.need(os.path.isfile(path), f"{h.CHECKS_DOC} not found")
    with open(path, encoding="utf-8") as f:
        doc = f.read()
    h.need(any("rule line" in l.lower() for l in doc.splitlines()),
           f"{h.CHECKS_DOC} has no line naming the rule-line check (no 'rule line' in it)")


if __name__ == "__main__":
    h.main(test)
