"""C5: scripts/run-checks.py runs the skills mode on the pull request's copy
on every pull request and reports it as its own line; a fault makes the
run red.

Copies of <pr_root> in a temp folder (all files kept): `base`, and `pr`, a
copy of base with a planted skills/x/SKILL.md holding one block whose
label `Keep the old plan for Claimwise` has six words (no option marked, a No answer
line). run-checks.py from base is run as the workflow runs it:
`python3 <base>/scripts/run-checks.py --base <base> --pr <tree> --changed <list>`.
- Clean run: --pr base, the list holds `docs/checks.md`. Expect a line
  starting `PASS` that names the skills mode (says "skill"), apart from the
  capture line.
- Planted run, the list holds `skills/x/SKILL.md`: expect exit 1 and a line
  starting `FAIL` that says "skill", whose output (the FAIL line and the
  `|` lines under it) names x/SKILL.md.
- Planted run, the list holds only `docs/checks.md` (no skill changed):
  same expectation, as the skills mode runs on every pull request.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def fail_blocks(out):
    blocks, cur = [], None
    for line in out.splitlines():
        if line.startswith("FAIL "):
            cur = [line]
            blocks.append(cur)
        elif cur is not None and re.match(r"\s+\|", line):
            cur.append(line)
        else:
            cur = None
    return blocks


def run_checks(base, pr, work, changed):
    lst = os.path.join(work, "changed.txt")
    with open(lst, "w", encoding="utf-8") as f:
        f.write(changed + "\n")
    return h.run_py(os.path.join(base, h.RUN_CHECKS), ["--base", base, "--pr", pr, "--changed", lst], base)


def test(root):
    errors = []
    work = h.workdir()
    try:
        base = h.copy_root(root, os.path.join(work, "base"), wipe=False)
        pr = h.copy_root(base, os.path.join(work, "pr"), wipe=False)
        text, _ = h.doc(h.block(["Keep the old plan for Claimwise", "Change it"]))
        h.write(pr, h.PLANT_SKILL, text)

        code, out = run_checks(base, base, work, "docs/checks.md")
        own = [l for l in out.splitlines() if l.startswith("PASS ") and re.search(r"skill", l, re.I)
               and "no capture changed" not in l]
        if not own:
            errors.append(f"clean copy: no line starting PASS names the skills mode (says 'skill'); run-checks exit "
                          f"{code}, last lines:\n" + h.tail(out))
        for changed in (h.PLANT_SKILL, "docs/checks.md"):
            code, out = run_checks(base, pr, work, changed)
            hits = [b for b in fail_blocks(out) if re.search(r"skill", b[0], re.I)
                    and any("x/SKILL.md" in l for l in b)]
            if code != 1 or not hits:
                errors.append(f"planted 6-word label in {h.PLANT_SKILL}, changed list {changed!r}: expected exit 1 and "
                              "a FAIL line saying 'skill' whose output names x/SKILL.md; got exit "
                              f"{code}, last lines:\n" + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
