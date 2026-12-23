"""C8: the checks doc lists each job, its script, its input, and what each
exit code means.

docs/checks.md must: name the workflow file and the "checks" job; name each
script the job runs (run-checks, check-refs, check-templates, check-words,
check-data, check-messages, merge-gate); name each input (the PR's files,
tests/checks/check-data/pass/sample with docs/data-contract.md,
tests/captures/, tests/checks/, tests/tickets/); say what exit 0, exit 1 and
exit 2 mean (2 = cannot check, counted as red). Every check name the runner
actually prints (PASS/FAIL lines on a real run) must appear in the doc, so a
job cannot exist without being documented.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    path = os.path.join(root, "docs", "checks.md")
    h.need(os.path.isfile(path), "docs/checks.md not found")
    doc = open(path, encoding="utf-8").read()
    low = doc.lower()
    for word in ["checks.yml", "pull_request_target", "run-checks", "check-refs", "check-templates",
                 "check-words", "check-data", "check-messages", "merge-gate",
                 "tests/checks/check-data/pass/sample", "data-contract.md", "tests/captures",
                 "tests/checks/", "tests/tickets", "expect.txt", "self-test", "tests-untouched"]:
        h.need(word.lower() in low, f"docs/checks.md does not mention '{word}'")
    for code in ("0", "1", "2"):
        h.need(re.search(r"(exit(s| code)?|code)[^\n]{0,40}\b" + code + r"\b|\b" + code + r"\b[^\n]{0,10}(exit|means|=|:|\|)", low),
               f"docs/checks.md does not say what exit {code} means")
    h.need(re.search(r"cannot check", low), "docs/checks.md does not say exit 2 means 'cannot check'")
    two = [l for l in low.splitlines() if re.search(r"\b2\b", l) and "cannot check" in l]
    h.need(two and any("red" in l or "fail" in l for l in two),
           "docs/checks.md does not say that exit 2 (cannot check) counts as red")

    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        h.write(os.path.join(pr, "tests", "captures", "zz-good.md"), h.GOOD_CAPTURE)
        code, out = h.run_checks(tmp, changed=["tests/captures/zz-good.md"])
        names = set()
        for l in h.pass_lines(out) + h.fail_lines(out):
            parts = l.split()
            if len(parts) > 1:
                names.add(re.split(r"[/:\s(]", parts[1])[0])
        h.need(names, "the runner printed no PASS/FAIL lines")
        missing = sorted(n for n in names if n and n.lower() not in low)
        h.need(not missing, f"checks the runner prints but docs/checks.md does not list: {missing}")
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
