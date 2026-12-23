"""C3: the topics confirm shows one line per topic, not five labelled lines.

Reads skills/ci-system-setup/SKILL.md of <repo_root>, the topics step (from
the line starting "**The topics step" to the line starting "**4."):
- no sentence names four or more of the five topic labels ("Why it
  matters", "We look for", "We leave out", "Where it moves", "How often it
  moves") unless it says they stay in a file ("file") or is negated;
- it says the message shows one line per topic: a sentence, read with the
  next, holding "one line" and "topic";
- each example message in it (a fenced block or a blockquote) holds none of
  the five labels.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

LABELS = ["why it matters", "we look for", "we leave out", "where it moves", "how often it moves"]


def test(root):
    errors = []
    skill = c.read(root, c.SETUP)
    step = c.need_section(skill, r"^\*\*The topics step", r"^\*\*4\.", "the topics step")
    for s in c.sentences(step):
        sl = s.lower()
        n = sum(1 for l in LABELS if l in sl)
        if n >= 4 and "file" not in sl and not c.negated(s):
            errors.append(f"the topics step still shows {n} labelled lines per topic: {s[:140]!r}")
    if not any("one line" in w and "topic" in w for w in c.windows(step)):
        errors.append("the topics step does not say each topic shows as one line (a sentence holding 'one line' and 'topic')")
    for e in c.examples(step):
        found = [l for l in LABELS if l in e.lower()]
        if found:
            errors.append(f"an example topics message still shows labelled lines {found}")
    return errors


if __name__ == "__main__":
    c.main(test)
