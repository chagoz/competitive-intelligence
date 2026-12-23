"""C2 (a), round 1 B1: the setup guide no longer promises a setup question
that setup never asks.

Setup (skills/ci-system-setup) never adds competitor data: Phase 2 "never
adds a competitor ... or any row of real data", and no step asks whether
to research the direct competitors now or in a batch. A stranger told to
wait for that question, and that skipping it is the most common failure,
waits for nothing.

Asserts, in docs/setup-guide.md (HTML comments removed), sentence by
sentence:
 1. no "evidence batch" (any case), unless a negation just before it
    denies it ("no evidence batch", "does not run an evidence batch");
 2. no sentence that has setup asking whether to research ("asks whether"
    or "asks if", with "research"), and no sentence that has setup
    offering or proposing to research competitors ("offers to research",
    "proposes researching", with "competitor"), unless that verb is
    negated ("does not ask", "never offers"); a sentence that denies the
    old claim, such as "Setup does not ask whether to research your
    competitors", passes;
 3. no sentence pairing "batch" with "research", unless negated before
    "batch";
 4. no sentence saying skipping a step is the most common way setup goes
    wrong ("most common way" with "wrong").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

guide = h.read("docs/setup-guide.md")
if guide is None:
    h.finish(["docs/setup-guide.md is missing"], "")
problems = []
for s in h.sentences(guide):
    low = s.lower()
    m = re.search(r"evidence\s+batch", low)
    if m and not h.negated(low, m.start(), 5):
        problems.append('docs/setup-guide.md still names an "evidence batch" setup step: ' + s[:160])
        continue
    ask = r"\basks? (whether|if)\b"
    offer = r"\b(offer|propos)\w*\s+(\w+\s+){0,2}?research"
    if re.search(ask, low) and "research" in low and not h.all_negated(low, ask):
        problems.append("docs/setup-guide.md says setup asks whether to research: " + s[:160])
    elif re.search(offer, low) and "competitor" in low and not h.all_negated(low, offer):
        problems.append("docs/setup-guide.md says setup offers to research competitors: " + s[:160])
    elif "batch" in low and "research" in low and not h.negated(low, low.index("batch"), 5):
        problems.append("docs/setup-guide.md pairs a batch with research: " + s[:160])
    if "most common way" in low and "wrong" in low:
        problems.append("docs/setup-guide.md still calls a skipped step the most common failure: " + s[:160])
h.finish(problems, "the setup guide promises no competitor research question in setup")
