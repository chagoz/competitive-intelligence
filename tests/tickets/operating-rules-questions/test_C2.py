"""C2: skills mode also reads the fenced message blocks in <root>/rules/*.md,
with the same rules as for skills and templates (M11, M10, the title emoji),
and the repo itself passes, its real rules files included.

Each planted case is a fresh full copy of <pr_root> in a temp folder (real
skills, templates and rules kept: rules/language-guidelines.md holds the
emoji list and the method names) with a planted rules/x.md. The check run is
`python3 <copy>/scripts/check-messages.py --skills <copy>`.
Fail cases, each expecting exit 1 and a FAIL line naming rules/x.md, the
rule and a line number from the block's opening to its closing fence:
- options inline (`**Next:** **A.** Keep the plan · **B.** Change it`) and
  no `*No answer` line: M11.
- options as `- **A.** ...` lines and no `*No answer` line: M11.
- the label `Keep the old plan for Claimwise` (6 words), No answer line
  present: M10.
- the title `**🦄 Which plan goes to Claimwise?**` (🦄 is not on the emoji
  list), otherwise clean: the word "emoji", any case.
- an option `Keep the plan *(suggested)*`, No answer line present: M10 (no
  option carries a mark, the owner's decision in setup-asks-only).
Every other planted option carries no mark.
Pass case, expecting exit 0 and no FAIL line: rules/x.md holding a clean
dash-form block, a clean inline `**Next:**` block titled `📤 ...`, and a
block whose label has five words (`Keep the plan for Claimwise`).
Repo case: `python3 <pr_root>/scripts/check-messages.py --skills <pr_root>`,
read only, exits 0 with no FAIL line.
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# No option carries a mark (owner's decision, setup-asks-only, 2.36.0), so the
# clean planted options are unmarked.
GOOD = ["Keep the plan", "Change it"]


def test(root):
    errors = []
    work = h.workdir()
    n = [0]

    def fresh():
        n[0] += 1
        return h.copy_root(root, os.path.join(work, f"c{n[0]}"))

    def fail_case(what, b, rule):
        c = fresh()
        text, spans = h.doc(b)
        h.write(c, h.PLANT_RULE, text)
        code, out = h.skills_mode(c)
        lo, hi = spans[0]
        if code != 1 or not h.located(h.fail_lines(out), h.PLANT_RULE, rule, lo, hi):
            errors.append(f"{what}: expected exit 1 and a FAIL line naming {h.PLANT_RULE}, {rule} and a line "
                          f"from {lo} to {hi}; got exit {code}:\n" + h.tail(out))

    try:
        fail_case("a rules block with inline Next options and no No answer line",
                  h.block(GOOD, silence=None, inline=True), "M11")
        fail_case("a rules block with dash options and no No answer line",
                  h.block(GOOD, silence=None), "M11")
        fail_case("a rules block with the 6-word label 'Keep the old plan for Claimwise'",
                  h.block(["Keep the old plan for Claimwise", "Change it"]), "M10")
        fail_case("a rules block whose option carries the mark '(suggested)'",
                  h.block(["Keep the plan *(suggested)*", "Change it"]), "M10")
        fail_case("a rules block titled with 🦄, not on the emoji list",
                  h.block(GOOD, question="**🦄 Which plan goes to Claimwise?**"), "emoji")

        c = fresh()
        text, _ = h.doc(h.block(GOOD),
                        h.block(GOOD, question="**📤 Where does the Sample Group edition live?**", inline=True),
                        h.block(["Keep the plan for Claimwise", "Change it"]))
        h.write(c, h.PLANT_RULE, text)
        code, out = h.skills_mode(c)
        if code != 0 or h.fail_lines(out):
            errors.append(f"clean planted {h.PLANT_RULE}: expected exit 0 and no FAIL line, got exit {code}:\n"
                          + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)

    code, out = h.skills_mode(root)
    if code != 0 or h.fail_lines(out):
        errors.append(f"skills mode on the repo itself: expected exit 0 and no FAIL line, got exit {code}:\n"
                      + h.tail(out, 20))
    return errors


if __name__ == "__main__":
    h.main(test)
