"""C1: skills mode checks every fenced block holding an option line in
<root>/skills/*/SKILL.md and <root>/templates/*.md, prints one FAIL line per
fault with file and line, and exits 1 on any fault, 0 when clean.

Each case is a copy of <pr_root> in a temp folder, with every
skills/*/SKILL.md and templates/*.md removed, then planted files. The
check run is `python3 <copy>/scripts/check-messages.py --skills <copy>`.
- Clean: skills/x/SKILL.md holds a block with `- **A.** Keep the plan`
  and `- **B.** Change it` and a `*No answer: ...*` line;
  templates/x.md holds the same block without the leading `- `. Expect exit
  0 and no line holding FAIL.
- Faults: skills/x/SKILL.md holds three blocks: one with the label `Keep the
  old plan for Claimwise now` (7 words, dash form), one with `Hold the plan
  for Example Pay` (6 words, no dash), one clean; templates/x.md holds one
  block with `Send the new plan to Claimwise today` (7 words). Each fault
  block is otherwise clean (no option marked, a No answer line). Expect
  exit 1; exactly two FAIL lines name skills/x/SKILL.md, one with a line number inside each fault block (from
  its opening to its closing fence); exactly one FAIL line names
  templates/x.md, with a line number inside its block.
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
        clean = h.copy_root(root, os.path.join(work, "clean"))
        text, _ = h.doc(h.block(GOOD))
        h.write(clean, h.PLANT_SKILL, text)
        text, _ = h.doc(h.block(GOOD, dash=False))
        h.write(clean, h.PLANT_TEMPLATE, text)
        code, out = h.skills_mode(clean)
        if code != 0 or h.fail_lines(out):
            errors.append(f"clean planted skill and template: expected exit 0 and no FAIL line, got exit {code}:\n"
                          + h.tail(out))

        bad = h.copy_root(root, os.path.join(work, "bad"))
        sk_text, sk_spans = h.doc(h.block(["Keep the old plan for Claimwise now", "Change it"]),
                                  h.block(["Hold the plan for Example Pay", "Drop it"], dash=False),
                                  h.block(GOOD))
        h.write(bad, h.PLANT_SKILL, sk_text)
        tp_text, tp_spans = h.doc(h.block(["Send the new plan to Claimwise today", "Wait"], dash=False))
        h.write(bad, h.PLANT_TEMPLATE, tp_text)
        code, out = h.skills_mode(bad)
        fl = h.fail_lines(out)
        if code != 1:
            errors.append(f"planted faults: expected exit 1, got exit {code}:\n" + h.tail(out))
        for rel, spans, want in ((h.PLANT_SKILL, sk_spans[:2], 2), (h.PLANT_TEMPLATE, tp_spans, 1)):
            named = [l for l in fl if rel in l]
            if len(named) != want:
                errors.append(f"{rel}: expected {want} FAIL line(s) naming the file (one per fault), got "
                              f"{len(named)}:\n" + ("\n".join(named) or h.tail(out)))
            for lo, hi, _ in spans:
                if not [l for l in named if any(h.has_num(l, k) for k in range(lo, hi + 1))]:
                    errors.append(f"{rel}: no FAIL line names the file with a line number from {lo} to {hi} "
                                  "(the fault's block)")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
