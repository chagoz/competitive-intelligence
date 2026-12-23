"""C2 (b), round 1 B2: the FAQ fix for an empty data folder no longer sends
the reader to a setup offer that does not exist.

Setup never offers to research the direct competitors (skills/
ci-system-setup, Phase 2 never adds a competitor or any row of real data),
so "write continue setup and say yes when it offers to research your
direct competitors" is a dead end.

Asserts, in docs/faq.md (HTML comments removed):
 1. no "evidence batch" (any case);
 2. no sentence pairing "continue setup" with research ("research",
    "look up", or "competitors' profiles"; the skill trigger "set up
    competitor profile for" is not read as research here),
    unless every such word is negated just before it ("does not
    research");
 3. no sentence saying setup or Claude offers to research competitors
    ("offers to research" or "offer to research"), unless the offer is
    negated ("never offers to research").
The empty-folder row may stay, reworded, or go. Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

faq = h.read("docs/faq.md")
if faq is None:
    h.finish(["docs/faq.md is missing"], "")
problems = []
if re.search(r"evidence\s+batch", faq, re.I):
    problems.append('docs/faq.md still names an "evidence batch"')
RESEARCH = r"\bresearch|\blooks? up\b|\blooking up\b|\bcompetitors'? profiles?\b|\bcompetitor's profiles?\b|\bprofiles? (of|for) (your |each |the )?competitors?\b"
OFFER = r"\boffers? to research\b"
for s in h.sentences(faq):
    low = s.lower()
    if "continue setup" in low and re.search(RESEARCH, low) and not h.all_negated(low, RESEARCH):
        problems.append("docs/faq.md sends the reader to continue setup for research: " + s[:160])
    elif re.search(OFFER, low) and not h.all_negated(low, OFFER):
        problems.append("docs/faq.md promises an offer to research: " + s[:160])
h.finish(problems, "the FAQ sends no one to a research offer setup does not make")
