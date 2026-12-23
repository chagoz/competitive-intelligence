"""C2 (d), round 1 B4: the setup guide no longer says setup suggests when
the digest should run.

Setup (skills/ci-system-setup) proposes no day or time for any scheduled
run; the operator picks them when creating the scheduled task.

Asserts, in docs/setup-guide.md (HTML comments removed): no sentence has
setup as the subject of "suggest", "propose", "recommend", "pick" or
"choose" (any form; "setup" followed within three words by the verb, as
in "Setup suggests" or "the setup skill proposes"), with a run time word
after the verb ("run", "schedul", "time", "day", "cadence", "when").
"picks up" is not read as picking. A negation counts only when it sits
between "setup" and that verb ("Setup does not suggest", "Setup never
picks"), not any "no" elsewhere in the sentence. Advice in the docs' own
voice, such as "We recommend scheduling the digest for Monday", is not
read. Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

guide = h.read("docs/setup-guide.md")
if guide is None:
    h.finish(["docs/setup-guide.md is missing"], "")
VERB = re.compile(r"\bsetup((?:\s+[\w'’]+){0,3}?)\s+(suggest|propos|recommend|pick|chos|choos)\w*\b(?!\s+up\b)")
TIME = re.compile(r"\b(run|runs|schedul\w*|time|times|day|days|cadence|when)\b")
problems = []
for s in h.sentences(guide):
    low = s.lower()
    for m in VERB.finditer(low):
        if h.NEG.search(m.group(1)):
            continue
        if TIME.search(low, m.end()):
            problems.append("docs/setup-guide.md says setup suggests run times: " + s[:160])
            break
h.finish(problems, "the setup guide does not say setup suggests when runs happen")
