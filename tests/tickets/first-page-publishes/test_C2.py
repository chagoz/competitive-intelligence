"""C2: each later run adds the profiles its edition names or changes.

A live run is the real proof (C5, [kit]). On main the method republishes
only the profiles a run changed, so a competitor a later edition names but
did not change would have no view to link to.

Asserts:
 1. rules/operating-rules.md section 11, Publishing profiles, its Claude
    Artifact part, holds one sentence about each later run (each, every,
    later or next; run or edition) that adds (add, adds, added) the
    profiles (profile, view, competitor or "ones") it names (name, names,
    named) or changes (a form of change).
 2. The Claude Artifact paragraphs of templates/read-layer-adapters.md
    hold such a sentence too.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ADDS = (r"\b(each|every|later|next)\b", r"\b(run|runs|edition)\b", r"\badd(s|ed|ing)?\b",
        r"\b(profiles?|views?|competitors?|ones)\b", r"\bnam(e|es|ed)\b", r"\bchang(e|es|ed)\b")


def test(root):
    errors = []
    if not h.find_sentence(h.rules_claude_units(root), *ADDS):
        errors.append(f"{h.RULES} Publishing profiles (Claude Artifact) does not say, in one sentence, that each "
                      "later run adds the profiles its edition names or changes")
    if not h.find_sentence(h.adapter_claude_units(root), *ADDS):
        errors.append(f"{h.ADAPTERS} (Claude Artifact paragraphs) does not say, in one sentence, that each later "
                      "run adds the profiles its edition names or changes")
    return errors


if __name__ == "__main__":
    h.main(test)
