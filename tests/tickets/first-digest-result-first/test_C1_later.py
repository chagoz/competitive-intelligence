"""C1, later digests: a clear pick of three starts the writing with no second
confirmation.

Reads Phase 1 Step 10 of <repo_root>/skills/weekly-digest/SKILL.md (from
"### Step 10" to "## Phase 2"), prose only (fenced examples left out):
- a sentence, read with the next, holds the pick of three ("three letters",
  "exactly three" or "the three"), that the writing starts ("writ" or
  "start"), and a negated clause holding "confirm" or "restat" (such as "no
  second confirmation" or "without a restatement");
- no clause still makes an agreed restatement the condition for every pick:
  a clause holding "restat" and "agree", not negated, in a sentence that
  names no partial, changed or unclear reply ("partial", "chang",
  "unclear", "modif").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def test(root):
    errors = []
    prose = c.without_examples(c.step10(root))
    ok = False
    for w in c.windows(prose):
        if re.search(r"(three letters|exactly three|the three)", w) and re.search(r"(writ|start)", w) and \
                any(c.negated(k) and re.search(r"(confirm|restat)", k) for k in c.clauses(w)):
            ok = True
            break
    if not ok:
        errors.append("Step 10 has no sentence saying a clear pick of three starts the writing with no second "
                      "confirmation ('three letters', 'exactly three' or 'the three', 'writ' or 'start', and a "
                      "negated clause with 'confirm' or 'restat')")
    bad = []
    for s in c.sentences(prose):
        s2 = re.sub(r"[*_`]", "", s)
        if re.search(r"(partial|chang|unclear|modif)", s2, re.I):
            continue
        for k in c.clauses(s2):
            kl = k.lower()
            if "restat" in kl and "agree" in kl and not c.negated(k):
                bad.append(s2.strip()[:200])
    if bad:
        errors.append("Step 10 still makes an agreed restatement the condition for every pick: " + " | ".join(bad[:3]))
    return errors


if __name__ == "__main__":
    c.main(test)
