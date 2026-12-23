"""C1: a first share on a Claude page with 26 real profiles
publishes the digest page and the profiles it names, with no stop and no
question.

A live run is the real proof (C5, [kit]). This test reads the method the run
follows, which on main never says which profiles a new profiles page holds,
so a run tried to put every profile on it and stopped.

Asserts:
 1. rules/operating-rules.md section 11, Publishing profiles, its Claude
    Artifact part, holds one sentence that is about a new or first profiles
    page (new, first or creates; page or artifact) and says what it holds:
    the competitors the edition names (name, names or named) and the
    profiles the run changed (a form of change).
 2. The Claude Artifact paragraphs of templates/read-layer-adapters.md
    (the profile view note and its neighbours) hold such a sentence too.
 3. One of the two says the run never stops or asks over this: one
    sentence holds a negation (never, no, not, without) and stop, stops,
    ask, asks or question.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

HOLDS = (r"\b(new|first|creates?|created|creating)\b", r"\b(page|artifact)\b", r"\bnam(e|es|ed)\b",
         r"\bchang(e|es|ed)\b")
NO_STOP = (r"\b(never|no|not|without)\b", r"\b(stops?|stopping|asks?|asking|questions?)\b")


def test(root):
    errors = []
    rules, adapters = h.rules_claude_units(root), h.adapter_claude_units(root)
    if not h.find_sentence(rules, *HOLDS):
        errors.append(f"{h.RULES} Publishing profiles (Claude Artifact) does not say, in one sentence, that a new "
                      "profiles page holds the competitors the edition names and the profiles the run changed")
    if not h.find_sentence(adapters, *HOLDS):
        errors.append(f"{h.ADAPTERS} (Claude Artifact, profile view) does not say, in one sentence, that a new "
                      "profiles page holds the competitors the edition names and the profiles the run changed")
    if not h.find_sentence(rules + adapters, *NO_STOP):
        errors.append(f"neither {h.RULES} Publishing profiles nor {h.ADAPTERS} says the run never stops or asks "
                      "about which profiles the page holds")
    return errors


if __name__ == "__main__":
    h.main(test)
