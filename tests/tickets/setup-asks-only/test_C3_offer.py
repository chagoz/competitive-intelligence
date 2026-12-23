"""C3: the first digest offer (Step 1.7 step 5) is one short ask.

Reads skills/ci-system-setup/SKILL.md of <repo_root>, step 5 of Step 1.7
(from the line starting "**5." to "### Phase 1 output"):
- it explains nothing the operator does not need: "12 months", "in full",
  "when something happens", "pick the three", "the three that matter",
  "competitor history" and "sources we check" appear only in a negated
  clause (no explanation of coverage, the 12 months, the pick or the data
  folder);
- it says the offer is one ask: a sentence, read with the next, holding
  "one" and "ask" or "question";
- it caps its length at about 60 words: it names "N words" with N at most
  60, or every example message in it (a fenced block or a blockquote) is at
  most 60 words and there is at least one;
- it opens with what is missing or ready: a sentence, read with the next,
  holding "missing", "ready", and "open", "lead", "start", "first" or
  "title".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

TERMS = ["12 months", "in full", "when something happens", "pick the three", "the three that matter",
         "competitor history", "sources we check"]


def test(root):
    errors = []
    step = c.snapshot_step(root, 5)
    for t, s in c.unnegated_terms(step, TERMS):
        errors.append(f"the first digest offer still explains the system ({t!r}): {s[:140]!r}")
    ws = c.windows(step)
    if not any(re.search(r"\bone\b", w) and re.search(r"\bask\b|\bquestion\b", w) for w in ws):
        errors.append("step 5 does not say the offer is one ask (a sentence holding 'one' and 'ask' or 'question')")
    caps = [int(n) for n in re.findall(r"(\d+)\s+words", step)]
    ex = [e for e in c.examples(step) if e.strip()]
    if not (any(n <= 60 for n in caps) or (ex and all(c.word_count(e) <= 60 for e in ex))):
        counts = [c.word_count(e) for e in ex]
        errors.append("step 5 neither caps the offer at 60 words or fewer ('N words') nor shows example messages "
                      f"of 60 words or fewer (example word counts: {counts or 'none'})")
    if not any("missing" in w and "ready" in w and re.search(r"\b(open\w*|lead\w*|start\w*|first|title)\b", w) for w in ws):
        errors.append("step 5 does not say the offer opens with what is missing or ready "
                      "(a sentence holding 'missing', 'ready' and 'opens', 'leads', 'starts', 'first' or 'title')")
    return errors


if __name__ == "__main__":
    c.main(test)
