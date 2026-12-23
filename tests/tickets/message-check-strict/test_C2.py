"""C2: in skills mode and capture mode, M10 fails (not warns) on an option
label of more than five words, a placeholder in brackets counted as one
word. A label holding a colon does not fail for it. A label that is exactly
a method name listed on the "Method names allowed as labels:" line of
rules/language-guidelines.md, read from that file, may be longer. No option
carries a mark (owner's decision, setup-asks-only): a label marked
`*(suggested)*` or `(suggested)` fails M10, even when it is short.

Each case is a fresh copy of <pr_root> in a temp folder, with every
skills/*/SKILL.md and templates/*.md removed. Skills mode runs
`python3 <copy>/scripts/check-messages.py --skills <copy>` on a planted
skills/x/SKILL.md; capture mode runs
`python3 <copy>/scripts/check-messages.py <copy>/tests/captures/planted-capture.md`
on a planted capture (`## Message 1`, a bold question, options, a
`*No answer: ...*` line).
Skills mode:
- pass, exit 0 and no FAIL line: one file with blocks whose first labels
  are `Keep the old plan` (4 words), `Keep the plan for Claimwise` (5
  words), `Keep [the competitor name] as it is` (5 words, the placeholder
  one word) and `Go: now` (a colon).
- fail, exit 1 and a FAIL line naming skills/x/SKILL.md, M10 and a line
  inside the block: label `Keep the old plan for Claimwise` (6 words);
  label `Keep [the competitor name] as it is now` (6 words); label `Where
  buyers move next after the demo` (7 words) while that name is not listed;
  label `Keep the plan *(suggested)*` and, in another case, `Keep the plan
  (suggested)` (a mark).
- pass, exit 0: label `Where buyers move next after the demo` once the
  copy's guidelines list it on the "Method names allowed as labels:" line.
Capture mode:
- pass, exit 0 and no FAIL line: labels `Keep the plan for Claimwise`
  and `Keep [the competitor name] as it is`; in another capture, `Go: now`
  and `Wait`.
- fail, exit 1 and a FAIL line holding M10: `Keep the old plan for
  Claimwise`; `Where buyers move next after the demo` not listed;
  `Keep the plan *(suggested)*` (a mark).
- pass, exit 0: `Where buyers move next after the demo` once listed.
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

METHOD = "Where buyers move next after the demo"
SIX = "Keep the old plan for Claimwise"


def test(root):
    errors = []
    work = h.workdir()
    n = [0]

    def fresh(listed=False):
        n[0] += 1
        c = h.copy_root(root, os.path.join(work, f"c{n[0]}"))
        if listed:
            h.add_method_name(c, METHOD)
        return c

    def skills_pass(what, blocks, listed=False):
        c = fresh(listed)
        text, _ = h.doc(*blocks)
        h.write(c, h.PLANT_SKILL, text)
        code, out = h.skills_mode(c)
        if code != 0 or h.fail_lines(out):
            errors.append(f"skills mode, {what}: expected exit 0 and no FAIL line, got exit {code}:\n" + h.tail(out))

    def skills_fail(what, labels, listed=False):
        c = fresh(listed)
        text, spans = h.doc(h.block(labels))
        h.write(c, h.PLANT_SKILL, text)
        code, out = h.skills_mode(c)
        lo, hi, _ = spans[0]
        if code != 1 or not h.located(h.fail_lines(out), h.PLANT_SKILL, "M10", lo, hi):
            errors.append(f"skills mode, {what}: expected exit 1 and a FAIL line naming {h.PLANT_SKILL}, M10 and "
                          f"a line from {lo} to {hi}; got exit {code}:\n" + h.tail(out))

    def capture_case(what, labels, want, listed=False):
        c = fresh(listed)
        code, out = h.capture_mode(c, h.capture(labels))
        m10 = [l for l in h.fail_lines(out) if "M10" in l]
        if want == 0 and (code != 0 or h.fail_lines(out)):
            errors.append(f"capture mode, {what}: expected exit 0 and no FAIL line, got exit {code}:\n" + h.tail(out))
        if want == 1 and (code != 1 or not m10):
            errors.append(f"capture mode, {what}: expected exit 1 and a FAIL line holding M10, got exit {code}:\n"
                          + h.tail(out))

    try:
        skills_pass("labels of four and five words, a placeholder as one word, a colon",
                    [h.block(["Keep the old plan", "Change it"]),
                     h.block(["Keep the plan for Claimwise", "Change it"]),
                     h.block(["Keep [the competitor name] as it is", "Drop it"]),
                     h.block(["Go: now", "Wait"])])
        skills_fail(f"a label of 6 words '{SIX}'", [SIX, "Change it"])
        skills_fail("a label of 6 words with a placeholder 'Keep [the competitor name] as it is now'",
                    ["Keep [the competitor name] as it is now", "Drop it"])
        skills_fail(f"the 7-word label '{METHOD}' when it is not a listed method name", [METHOD, "Not now"])
        skills_fail("a short label marked '*(suggested)*'", ["Keep the plan *(suggested)*", "Change it"])
        skills_fail("a short label marked '(suggested)'", ["Keep the plan (suggested)", "Change it"])
        skills_pass(f"the 7-word label '{METHOD}' once listed under M10",
                    [h.block([METHOD, "Not now"])], listed=True)

        capture_case("labels of five words or fewer, a placeholder as one word",
                     ["Keep the plan for Claimwise", "Keep [the competitor name] as it is"], 0)
        capture_case("a label holding a colon 'Go: now'", ["Go: now", "Wait"], 0)
        capture_case(f"a label of 6 words '{SIX}'", [SIX, "Change it"], 1)
        capture_case(f"the 7-word label '{METHOD}' when it is not listed", [METHOD, "Not now"], 1)
        capture_case("a short label marked '*(suggested)*'", ["Keep the plan *(suggested)*", "Change it"], 1)
        capture_case(f"the 7-word label '{METHOD}' once listed", [METHOD, "Not now"], 0, listed=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
