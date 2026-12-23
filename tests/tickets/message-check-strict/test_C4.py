"""C4: in skills mode and capture mode, M12 fails when a line holds a joint
code such as 1A or 2B and no other word; a code with a label word on the
same line passes.

Each case is a fresh copy of <pr_root> in a temp folder, with every
skills/*/SKILL.md and templates/*.md removed. Every planted block or
capture is otherwise clean: `- **A.** Keep the plan`,
`- **B.** Change it`, a `*No answer: ...*` line.
Skills mode (`python3 <copy>/scripts/check-messages.py --skills <copy>`,
on a planted skills/x/SKILL.md), the line added inside the block:
- `1A, 2B.` and, in another case, `2B`: exit 1 and a FAIL line naming
  skills/x/SKILL.md, M12 and a line inside the block.
- `1A keeps Claimwise, 2B drops Example Pay`: exit 0, no FAIL line.
Capture mode (`python3 <copy>/scripts/check-messages.py <capture>`, on a
planted `## Message 1` capture), the line added under the options:
- `1A, 2B.`: exit 1 and a FAIL line holding M12.
- `1A keeps Claimwise, 2B drops Example Pay`: exit 0, no FAIL line.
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

LABELLED = "1A keeps Claimwise, 2B drops Example Pay"


def test(root):
    errors = []
    work = h.workdir()
    try:
        k = 0
        for line, bad in (("1A, 2B.", True), ("2B", True), (LABELLED, False)):
            k += 1
            c = h.copy_root(root, os.path.join(work, f"s{k}"))
            text, spans = h.doc(h.block(GOOD, extra=["", line]))
            h.write(c, h.PLANT_SKILL, text)
            code, out = h.skills_mode(c)
            lo, hi, _ = spans[0]
            if bad and (code != 1 or not h.located(h.fail_lines(out), h.PLANT_SKILL, "M12", lo, hi)):
                errors.append(f"skills mode, the line {line!r}: expected exit 1 and a FAIL line naming "
                              f"{h.PLANT_SKILL}, M12 and a line from {lo} to {hi}; got exit {code}:\n" + h.tail(out))
            if not bad and (code != 0 or h.fail_lines(out)):
                errors.append(f"skills mode, the line {line!r}: expected exit 0 and no FAIL line, got exit {code}:\n"
                              + h.tail(out))
        for line, bad in (("1A, 2B.", True), (LABELLED, False)):
            k += 1
            c = h.copy_root(root, os.path.join(work, f"c{k}"))
            code, out = h.capture_mode(c, h.capture(GOOD, extra=["", line]))
            m12 = [l for l in h.fail_lines(out) if "M12" in l]
            if bad and (code != 1 or not m12):
                errors.append(f"capture mode, the line {line!r}: expected exit 1 and a FAIL line holding M12, "
                              f"got exit {code}:\n" + h.tail(out))
            if not bad and (code != 0 or h.fail_lines(out)):
                errors.append(f"capture mode, the line {line!r}: expected exit 0 and no FAIL line, got exit {code}:\n"
                              + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
