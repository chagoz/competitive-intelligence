"""C2: on a week with no candidate, no edition is written: the operator gets
one message to skip the week or fix and scan it again, with no option
marked, and skipping writes only the run record.

Reads Phase 1 of <pr_root>/skills/weekly-digest/SKILL.md (from "## Phase 1"
to "## Phase 2"):
- a fenced block holds the empty-week message as a decision block (M10)
  that never says "three", line by line:
    **📭 No edition this week.**
    Nothing new was worth sharing, [start date] to [end date]. [The market was quiet. | the cause]

    - **A.** Skip this week
    - **B.** [Search again | Fix, then search again]

    *No answer: no edition is written. We wait for your reply.*

    Details: reply "details" for [what the readout holds].
  where the context line opens "Nothing new was worth sharing", the block
  says "The market was quiet.", no option carries a mark such as
  " *(suggested)*" (owner's decision, setup-asks-only), every option line
  opens with "- ", no label (each alternative of B) is longer than five
  words or holds the cause, the silence line says what waits (M11) and the Details line
  (opening 'Details: reply "details" for ') comes last (M6, M3);
- Phase 1 no longer holds the old labels "A short edition with these" or
  "Fix it, then scan this week again";
- a prose paragraph that names skipping (skip) also names the run record
  and what is not written (a hub row, post options or no edition);
- a prose paragraph names the empty week (no candidate, no signal, empty
  week or no edition) and says no option is marked, and no option mark
  such as "(suggested)" is left in Phase 1. The suggestion rule this
  criterion first set was replaced by the owner's decision in
  setup-asks-only: no option is marked.
Anywhere in the same SKILL.md, a fenced block holds the "Fix, then search
again" follow-up, its non-blank lines exactly:
    **🩹 [The fix, in a few words, such as: Add a page where Claimwise posts dated news, such as their blog].**
    [How to do it, such as: Send us the link, or reply "done" once it's in your competitor list.]
    Once we have it, we search [start date] to [end date] again.
    Or reply "skip" to skip this week.
    *No answer: we don't search again until you reply.*
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# The approved wording since 2.21.0 (message-check-strict), set here over the
# harness's earlier strings so every test reads the same messages.
h.THIN_LABELS = ["Short edition", "Fix, then search again"]
h.THIN_TEMPLATE_OPTIONS = [("[next letter]", "Short edition"), ("[letter after]", "Fix, then search again")]
h.THIN_SILENCE = "*No answer: nothing is written. We wait for your reply.*"
h.EMPTY_OPTIONS = [("A", "Skip this week"), ("B", "[Search again | Fix, then search again]")]
h.EMPTY_SILENCE = "*No answer: no edition is written. We wait for your reply.*"

# No option carries a mark (owner's decision, setup-asks-only, 2.36.0).
MARK = re.compile(r"[(\[]\s*(?:suggested|recommended|default|best|preferred|our pick)\s*[)\]]", re.I)
NO_MARK_SAID = re.compile(r"\bno option is marked\b|\boptions? (?:carry|carries|bear|bears|get|gets) no mark\b"
                          r"|\bno option (?:carries|bears|gets) a mark\b|\boptions are never marked\b", re.I)
# The Details line's wording changed in setup-asks-only (it now names what the
# readout holds), so M6 is judged on its form: the last line opens with this.
DETAILS_START = 'Details: reply "details" for '
h.FIX_BLOCK = ["**🩹 [The fix, in a few words, such as: Add a page where Claimwise posts dated news, such as their blog].**",
               '[How to do it, such as: Send us the link, or reply "done" once it\'s in your competitor list.]',
               "Once we have it, we search [start date] to [end date] again.",
               'Or reply "skip" to skip this week.',
               "*No answer: we don't search again until you reply.*"]


def decision_block(block, what, *args, **kw):
    """h.check_decision_block with M10's limit as the rules now set it: each
    label five words or fewer, each alternative of a "[X | Y]" template label
    counted on its own."""
    long_ = f"{what}: option label longer than three words"
    errors = [e for e in h.check_decision_block(block, what, *args, **kw) if not e.startswith(long_)]
    for line in block.splitlines():
        m = h.OPTION.match(line.strip())
        if not m:
            continue
        label = m.group(2).strip()
        alts = label[1:-1].split(" | ") if label.startswith("[") and label.endswith("]") else [label]
        if any(len(a.split()) > 5 for a in alts):
            errors.append(f"{what}: option label longer than five words (M10): '{label}'")
    for line in block.splitlines():
        if h.BARE_OPTION.match(line) and MARK.search(line):
            errors.append(f"{what}: an option carries a mark, and options are never marked (M10): '{line.strip()}'")
    return errors


def fix_block(skill):
    """Errors unless a fenced block of SKILL.md is the "Fix, then search again"
    follow-up, its non-blank lines exactly h.FIX_BLOCK."""
    code, _ = h.blocks(skill)
    cands = [c for c in code if "The fix, in a few words" in c]
    if not cands:
        return [f"{h.SKILL}: no fenced 'Fix, then search again' follow-up block opening '{h.FIX_BLOCK[0]}'"]
    want = [l.replace("\ufe0f", "") for l in h.FIX_BLOCK]
    for c in cands:
        if [l.strip().replace("\ufe0f", "") for l in c.splitlines() if l.strip()] == want:
            return []
    got = " / ".join(l.strip() for l in cands[0].splitlines() if l.strip())
    return [f"{h.SKILL}: the 'Fix, then search again' follow-up block should read, line by line, "
            + " / ".join(h.FIX_BLOCK) + f"; found {got}"]


def test(root):
    errors = []
    skill = h.read(root, h.SKILL)
    errors += fix_block(skill)
    part = h.phase_1(skill)
    if not part:
        return errors + [f"{h.SKILL}: no '## Phase 1' section"]
    code, prose = h.blocks(part)
    msg = [c for c in code if "No edition this week" in h.norm(c)]
    if not msg:
        errors.append("Phase 1 has no fenced empty-week message opening 'No edition this week.'")
    for c in msg:
        errors += decision_block(
            c, "the empty-week message", "📭 No edition this week.", "Nothing new was worth sharing", h.EMPTY_OPTIONS,
            h.EMPTY_SILENCE, need_in_block=["The market was quiet."])
        nonblank = [l.strip() for l in c.splitlines() if l.strip()]
        if not nonblank or not nonblank[-1].startswith(DETAILS_START):
            errors.append(f"the empty-week message: the last line should be the Details line opening "
                          f"'{DETAILS_START}' (M6), found '{nonblank[-1] if nonblank else ''}'")
    flat = h.norm(part)
    for old in h.OLD_LABELS:
        if old in flat:
            errors.append(f"Phase 1 still holds the old option label '{old}'")
    skip = [p for p in prose if re.search(r"\bskip", p, re.I) and "run record" in p.lower()
            and re.search(r"hub|post option|no edition", p, re.I)]
    if not skip:
        errors.append("no paragraph says that skipping writes only the run record (no edition, no hub row, no post options)")
    rule = [p for p in prose if NO_MARK_SAID.search(h.norm(p))
            and re.search(r"no candidate|zero candidates|0 candidates|no signal|empty week|no edition", p, re.I)]
    if not rule:
        errors.append("no paragraph says that in the empty week no option is marked (M10)")
    if MARK.search(part):
        errors.append("Phase 1 still marks an option (M10): " + MARK.search(part).group(0))
    return errors


if __name__ == "__main__":
    h.main(test)
