"""C2 (c), round 1 B3: the claim that every setup step is tracked in
configuration.md, so continue setup picks up, is gone.

configuration.md is written only in Phase 2, once the data folder is built
(skills/ci-system-setup, "Record and confirm"); Phase 1 keeps nothing there,
and a lost Phase 1 conversation starts again from the opening. This is a
docs ticket: the test reads the docs only.

Asserts, in docs/setup-guide.md (HTML comments removed): no sentence with
a tracking or resuming word ("track", "tracked", "left off", "picks up
where", "resume", or "continue setup") has "configuration.md" in the same
sentence or in the sentence just before or after it in the same
paragraph, unless the sentence denies it: one of its tracking or resuming
words is negated just before it ("is not tracked", "cannot resume"). So
"Nothing is kept in configuration.md until the data folder is built, so
setup cannot resume before then" passes. Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

guide = h.read("docs/setup-guide.md")
if guide is None:
    h.finish(["docs/setup-guide.md is missing"], "")
CLAIM = r"\btrack(s|ed|ing)?\b|\bleft off\b|\bpick(s|ed)? up (where|from|again)\b|\bresum\w*|\bcontinue setup\b"
problems = []
for para in h.paragraphs(guide):
    sents = [s.lower() for s in h.sentences(para)]
    for i, low in enumerate(sents):
        hits = list(re.finditer(CLAIM, low))
        if not hits or any(h.negated(low, m.start()) for m in hits):
            continue
        near = sents[max(0, i - 1):i + 2]
        if any("configuration.md" in n for n in near):
            problems.append("docs/setup-guide.md says setup progress is kept in configuration.md, which setup does not do: "
                            + low[:160])
h.finish(problems, "the setup guide makes no resume claim on configuration.md")
