"""C7: docs/checks.md states the rule in plain words.

One section of docs/checks.md (from a '## ' heading to the next) speaks of
the test-writer pull request ('test-writer' or '--tests-pr') and says, in
that same section:
- a correction ('correct...') to a test already on main;
- when a ticket counts as built ('built');
- that unchanged tests ('unchanged') are run and decide it;
- that a new test still fails first ('new' together with 'fail').
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    path = os.path.join(root, "docs", "checks.md")
    h.need(os.path.isfile(path), "docs/checks.md not found")
    text = open(path, encoding="utf-8").read()
    sections = re.split(r"(?m)^## ", text)
    found = []
    for sec in sections[1:]:
        low = sec.lower()
        if not ("test-writer" in low or "--tests-pr" in low):
            continue
        has = {
            "a correction": re.search(r"\bcorrect", low) is not None,
            "built": re.search(r"\bbuilt\b", low) is not None,
            "unchanged": re.search(r"\bunchanged\b", low) is not None,
            "a new test that must fail": any(re.search(r"\bnew\b", p) and re.search(r"\bfail", p)
                                             for p in re.split(r"\n\s*\n", low)),
        }
        if all(has.values()):
            return
        found.append((sec.splitlines()[0], [k for k, v in has.items() if not v]))
    h.need(False, "no section of docs/checks.md about the test-writer pull request states the rule; "
                  f"missing per section: {found}")


if __name__ == "__main__":
    h.main(run)
