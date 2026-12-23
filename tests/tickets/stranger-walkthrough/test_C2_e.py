"""C2 (e), round 1 B5: the setup guide says how to start the first digest.

Setup ends on its first digest offer (skills/ci-system-setup, Step 1.7,
"Ready for your first digest", choice "Run your first digest now"), and the
weekly digest also starts on the trigger phrase `run competitive digest`
(skills/weekly-digest). A stranger needs both written down.

Asserts, in docs/setup-guide.md (HTML comments removed):
 1. a paragraph (or list item) naming the first digest ("first digest")
    and setup's offer: "offer" in any form, setup asking ("asks whether"
    or "asks if"), or the choice itself ("run your first digest");
 2. a section (a heading and its body, up to the next heading of any
    level) holding
    the phrase "run competitive digest" and speaking of the first run
    ("first digest", "first run" or "first edition") anywhere in it,
    list items included, so the phrase is given for starting the first
    digest by hand, not only for the scheduled task.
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
paras = [p.lower() for p in h.paragraphs(h.plain(guide))]
sections = [re.sub(r"\s+", " ", h.plain(b)).lower() for b in re.split(r"(?m)^(?=#+\s)", guide)]
OFFER = r"offer|\basks? (whether|if)\b|run your first digest"
FIRST = r"first (digest|run|edition)"
problems = []
if not any("first digest" in p and re.search(OFFER, p) for p in paras):
    problems.append("docs/setup-guide.md has no paragraph on setup's first digest offer")
if not any("run competitive digest" in b and re.search(FIRST, b) for b in sections):
    problems.append("docs/setup-guide.md never gives `run competitive digest` as the way to start the first digest")
h.finish(problems, "the setup guide says how the first digest starts")
