"""C1: when nobody answers, the run takes a quiet default, never shown as a
suggestion.

Reads rules/language-guidelines.md and skills/ci-system-setup/SKILL.md of
<repo_root>. Each must hold a sentence, read with the one after it, that
holds:
- "default";
- a word for no answer: "no answer", "nobody answers", "not answer",
  "doesn't answer", "does not answer", "no reply", "says nothing" or
  "silence";
- and that the default is quiet: "quiet", "no mark", "no suggestion", or
  "not" or "never" followed by "shown", "mark" or "suggest".
Any wording passes that holds these key words.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

SILENCE = re.compile(r"no answer|nobody answers|n[o']t answer|does not answer|no reply|says nothing|silence|no one answers")
QUIET = re.compile(r"\bquiet\b|\b(not|never)\b[^.]*\b(shown|show|mark\w*|suggest\w*)\b|\bno (mark|suggestion)")


def has_default(text):
    return any("default" in w and SILENCE.search(w) and QUIET.search(w) for w in c.windows(text))


def test(root):
    errors = []
    for r, where in ((c.GUIDE, "the rule book"), (c.SETUP, "the setup skill")):
        if not has_default(c.read(root, r)):
            errors.append(f"{r}: {where} has no sentence saying that when nobody answers the run takes a quiet "
                          "default, never shown or marked as a suggestion (key words: 'default', a no-answer word, "
                          "and 'quiet' or 'not/never shown/marked/suggested')")
    return errors


if __name__ == "__main__":
    c.main(test)
