"""C6: scripts/run-checks.py fails the pull request when CHANGELOG.md gains
an update headline that breaks the writing rules.

Copies of <pr_root> in a temp folder: `base`, and `pr`, a copy of base
whose CHANGELOG.md gains, as its newest line, the 99.0.1 entry
`**Your digest is now checked against the pricing page of Claimwise.**`.
run-checks.py from base is run as the workflow runs it:
`python3 <base>/scripts/run-checks.py --base <base> --pr <tree> --changed <list>`,
the list holding `CHANGELOG.md`.
- Clean run, --pr base: a line starting `PASS check-messages changelog`.
- Planted run, --pr pr: exit 1 and a line starting
  `FAIL check-messages changelog`.
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

NAME = "check-messages changelog"


def run_checks(base, pr, work, changed):
    lst = os.path.join(work, "changed.txt")
    with open(lst, "w", encoding="utf-8") as f:
        f.write(changed + "\n")
    return h.run_py(os.path.join(base, h.RUN_CHECKS), ["--base", base, "--pr", pr, "--changed", lst], base)


def test(root):
    errors = []
    work = h.workdir()
    try:
        base = h.copy_root(root, os.path.join(work, "base"))
        pr = h.copy_root(base, os.path.join(work, "pr"))
        h.plant(pr, h.entry("99.0.1", "Your digest is now checked against the pricing page of Claimwise."))

        code, out = run_checks(base, base, work, h.CHANGELOG)
        if not [l for l in (out or "").splitlines() if l.startswith(f"PASS {NAME}")]:
            errors.append(f"clean copy: no line starting 'PASS {NAME}'; run-checks exit {code}, last lines:\n"
                          + h.tail(out))
        code, out = run_checks(base, pr, work, h.CHANGELOG)
        if code != 1 or not [l for l in (out or "").splitlines() if l.startswith(f"FAIL {NAME}")]:
            errors.append(f"99.0.1 headline holding 'checked': expected exit 1 and a line starting 'FAIL {NAME}'; "
                          f"got exit {code}, last lines:\n" + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
