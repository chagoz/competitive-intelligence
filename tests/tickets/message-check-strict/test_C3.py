"""C3: in skills mode, a block with options and no line starting
`*No answer` fails (M11), and a block with a suggested mark fails (M10).
The criterion first failed only a second mark; the owner's decision
(setup-asks-only) is that no option carries a mark, so one mark fails.

Each case is a fresh copy of <pr_root> in a temp folder, with every
skills/*/SKILL.md and templates/*.md removed, and a planted
skills/x/SKILL.md; the run is
`python3 <copy>/scripts/check-messages.py --skills <copy>`.
- A block with `- **A.** Keep the plan`, `- **B.** Change it`
  and no No answer line: expect exit 1 and a FAIL line naming
  skills/x/SKILL.md, M11 and a line inside the block.
- A block with `- **A.** Keep the plan *(suggested)*`, `- **B.** Change it
  *(suggested)*` and a No answer line: expect exit 1 and a FAIL line naming
  skills/x/SKILL.md, M10 and a line inside the block.
- A block with `- **A.** Keep the plan *(suggested)*`, `- **B.** Change it`
  (one mark) and a No answer line: expect exit 1 and a FAIL line naming
  skills/x/SKILL.md, M10 and a line inside the block.
- The same block with no mark and `*No answer: the setup stays as it
  is.*`: expect exit 0 and no FAIL line.
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# No option carries a mark (owner's decision, setup-asks-only), so the clean
# block's options are unmarked; harness.GOOD still carries the old mark.
GOOD = ["Keep the plan", "Change it"]


def test(root):
    errors = []
    work = h.workdir()
    try:
        cases = [
            ("no No answer line", h.block(GOOD, silence=None), "M11"),
            ("two suggested marks", h.block(["Keep the plan *(suggested)*", "Change it *(suggested)*"]), "M10"),
            ("one suggested mark", h.block(["Keep the plan *(suggested)*", "Change it"]), "M10"),
            ("no mark and a No answer line",
             h.block(GOOD, silence="*No answer: the setup stays as it is.*"), None),
        ]
        for k, (what, blk, rule) in enumerate(cases):
            c = h.copy_root(root, os.path.join(work, f"c{k}"))
            text, spans = h.doc(blk)
            h.write(c, h.PLANT_SKILL, text)
            code, out = h.skills_mode(c)
            lo, hi, _ = spans[0]
            if rule is None:
                if code != 0 or h.fail_lines(out):
                    errors.append(f"{what}: expected exit 0 and no FAIL line, got exit {code}:\n" + h.tail(out))
            elif code != 1 or not h.located(h.fail_lines(out), h.PLANT_SKILL, rule, lo, hi):
                errors.append(f"{what}: expected exit 1 and a FAIL line naming {h.PLANT_SKILL}, {rule} and a line "
                              f"from {lo} to {hi}; got exit {code}:\n" + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
