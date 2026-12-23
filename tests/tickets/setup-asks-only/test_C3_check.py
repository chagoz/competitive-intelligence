"""C3: the setup messages pass the message check, and the check reads them.

- Runs `python3 <repo_root>/scripts/check-messages.py --skills <repo_root>`
  and asserts that no output line holding FAIL names
  skills/ci-system-setup/SKILL.md. (Faults in other files belong to other
  tickets and are not asserted here.)
- On a copy of <repo_root> in a temp folder, adds " *(suggested)*" after
  the Confirm option of the closing recap (Step 1.7 step 4, the first
  "A. Confirm" or "**A.** Confirm" there, written as the skill writes it),
  runs the same command on the copy, and asserts it exits 1 with a FAIL
  line naming skills/ci-system-setup/SKILL.md: the check reads the setup
  skill's own next-step blocks, so a pass means something.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

CONFIRM = re.compile(r"\b[A-H]\.(?:\*\*)?\s*Confirm\b")


def test(root):
    errors = []
    code, out = c.run_py(os.path.join(root, c.CHECK), ["--skills", root], root)
    if code is None or code == 2:
        return [f"check-messages.py --skills could not check:\n{c.tail(out)}"]
    for l in c.fail_lines(out):
        if c.SETUP in l:
            errors.append(f"the message check fails the setup skill: {l.strip()}")

    skill = c.read(root, c.SETUP)
    recap = c.snapshot_step(root, 4)
    m = CONFIRM.search(recap)
    if not m:
        errors.append("the closing recap (step 4) has no Confirm option to plant a mark on")
        return errors
    marked = recap[:m.end()] + " *(suggested)*" + recap[m.end():]
    work = c.workdir()
    try:
        copy = c.copy_root(root, os.path.join(work, "repo"), wipe=False)
        c.write(copy, c.SETUP, skill.replace(recap, marked, 1))
        code, out = c.run_py(os.path.join(copy, c.CHECK), ["--skills", copy], copy)
        named = [l for l in c.fail_lines(out) if c.SETUP in l]
        if code != 1 or not named:
            errors.append("the message check does not read the setup skill's next-step blocks: with *(suggested)* "
                          f"added to the closing recap's Confirm option it gives exit {code} and "
                          f"{len(named)} FAIL line(s) naming {c.SETUP}:\n{c.tail(out, 4)}")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    c.main(test)
