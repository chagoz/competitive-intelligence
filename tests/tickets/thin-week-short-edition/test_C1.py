"""C1: on a week with one or two candidates, the operator is asked to keep
those [n] for a short edition or to fix and scan the week again, never to
pick three, with the cause on the context line and no option marked.

Reads Step 9 and Step 10 of <pr_root>/skills/weekly-digest/SKILL.md (from
"### Step 9" to Phase 2):
- it names the thin week as one or two candidates ("one or two", "1 or 2"
  or "fewer than three");
- it holds the thin titles "Two signals for digest #[N]" and "One signal
  for digest #[N]" (bold marks ignored);
- it holds the thin question as a decision block (M10, M12) in a fenced
  block that never says "three", line by line:
    **🎯 Keep these [n] for digest #[N]?**
    [One line: Quiet market. | The cause, in a few words.]

    - **[next letter].** Short edition
    - **[letter after].** Fix, then search again

    *No answer: nothing is written. We wait for your reply.*
  where no option carries a mark such as " *(suggested)*" (owner's
  decision, setup-asks-only: options are never marked), every option line
  opens with "- ", no label is longer than five words or holds the cause,
  and the block says "Quiet market";
- it shows or states the singular question "Keep this one for digest
  #[N]?" for one candidate (bold marks ignored);
- one prose paragraph says the options continue the candidates' letters:
  it holds "C and D" (two candidates) and "B and C" (one candidate);
- Steps 9-10 no longer hold the old labels "A short edition with these"
  or "Fix it, then scan this week again";
- a prose paragraph names the cause (the market, and setup or search) and
  says no option is marked ("no option is marked", "options carry no
  mark" or "options are never marked"), and no option mark such as
  "(suggested)" is left in Steps 9-10. The suggestion rule this criterion
  first set (the suggested option follows the cause) was replaced by the
  owner's decision in setup-asks-only: the cause stays on the context
  line and no option is marked.
Reads rule M17 of <pr_root>/rules/language-guidelines.md (Part 4, from
"**M17." to the next rule or the end of Part 4): one line names the thin
week ("thin"), one or two candidates ("one or two" or "1 or 2") and says
every candidate is shown in full ("every candidate", "each candidate" or
"all candidates", and "in full").
Runs <pr_root>/skills/weekly-digest/digest_check.py sheet on planted sheets
in a temp folder, candidates lettered A and B, each question lettered after
them, the cause on the context line:
- 2 candidates, "**🎯 Keep these 2 for digest #12?**", "Quiet market.",
  "- **C.** Short edition", "- **D.** Fix, then search again", no option
  marked: passes;
- 1 candidate, "**🎯 Keep this one for digest #12?**", "2 groups not
  read.", "- **B.** Short edition", "- **C.** Fix, then search again", no
  option marked: passes.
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

# No option carries a mark (owner's decision, setup-asks-only, 2.36.0): a
# planted thin question names the cause on its context line and marks no
# option. The harness's thin_question still plants the old mark, so it is
# wrapped here.
_marked_question = h.thin_question


def _thin_question(*args, **kw):
    return _marked_question(*args, **kw).replace(" *(suggested)*", "")


h.thin_question = _thin_question
MARK = re.compile(r"[(\[]\s*(?:suggested|recommended|default|best|preferred|our pick)\s*[)\]]", re.I)
# A sentence saying options are unmarked, such as "no option is marked" or
# "Options carry no mark".
NO_MARK_SAID = re.compile(r"\bno option is marked\b|\boptions? (?:carry|carries|bear|bears|get|gets) no mark\b"
                          r"|\bno option (?:carries|bears|gets) a mark\b|\boptions are never marked\b", re.I)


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


def m17(rules):
    part4 = h.between(rules, r"^## PART 4\b", [r"^## ", r"^---\s*$"])
    rule = h.between(part4, r"^\*\*M17\.", [r"^\*\*M\d+\.", r"^#{1,3} "])
    if not rule:
        return [f"{h.RULES}: no rule M17 in Part 4"]
    for line in rule.splitlines():
        l = h.norm(line).lower()
        if ("thin" in l and re.search(r"\b(one or two|1 or 2)\b", l)
                and re.search(r"\b(every|each|all) candidates?\b", l) and "in full" in l):
            return []
    return [f"{h.RULES}, M17: no line says a thin-week sheet (one or two candidates) shows every candidate in full"]


def test(root):
    errors = []
    part = h.steps_9_10(h.read(root, h.SKILL))
    if not part:
        return [f"{h.SKILL}: no '### Step 9' section"]
    flat = h.norm(part)
    if not re.search(r"\b(one or two|1 or 2|fewer than three)\b", flat, re.I):
        errors.append("Steps 9-10 never name the thin week (one or two candidates)")
    for need in ["Two signals for digest #[N]", "One signal for digest #[N]",
                 "Keep these [n] for digest #[N]?", "Keep this one for digest #[N]?",
                 "Short edition", "Fix, then search again"]:
        if need not in flat:
            errors.append(f"Steps 9-10 do not hold the thin-week form: '{need}'")
    for old in h.OLD_LABELS:
        if old in flat:
            errors.append(f"Steps 9-10 still hold the old option label '{old}'")
    code, prose = h.blocks(part)
    q = [c for c in code if "Keep these [n]" in h.norm(c)]
    if not q:
        errors.append("the thin-week question 'Keep these [n] for digest #[N]?' is not in a fenced block")
    for c in q:
        errors += decision_block(
            c, "the thin-week question", "🎯 Keep these [n] for digest #[N]?", None, h.THIN_TEMPLATE_OPTIONS,
            h.THIN_SILENCE, need_in_block=["Quiet market"])
    if not any("C and D" in h.norm(p) and "B and C" in h.norm(p) for p in prose):
        errors.append("no paragraph of Steps 9-10 says the options continue the candidates' letters "
                      "(C and D with two candidates, B and C with one) (M12)")
    rule = [p for p in prose if NO_MARK_SAID.search(h.norm(p))
            and "market" in p.lower() and re.search(r"\b(setup|search)\b", p, re.I)]
    if not rule:
        errors.append("no paragraph of Steps 9-10 names the cause (market, setup or search) and says no option "
                      "is marked (M10)")
    if MARK.search(part):
        errors.append("Steps 9-10 still mark an option (M10): " + MARK.search(part).group(0))
    errors += m17(h.read(root, h.RULES))
    with h.tempdir() as tmp:
        for name, text in [("thin2-quiet.md", h.thin_sheet(2, "short")),
                           ("thin1-setup.md", h.thin_sheet(1, "fix"))]:
            code_, out = h.run_check(root, "sheet", name, text, tmp)
            if code_ != 0:
                errors.append(f"sheet check should pass the thin sheet {name}, got exit {code_}:\n{out}")
    return errors


if __name__ == "__main__":
    h.main(test)
