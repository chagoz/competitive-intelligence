"""C6: adding an edition to an existing Claude page is one exact insertion
and touches nothing else.

Read: the §11 block of rules/operating-rules.md (see harness.py), and
templates/read-layer-adapters.md.
- The §11 block says one: "one", "a single" or "single" within a few words
  of "insertion", "replacement", "exact replacement" or "edit".
- It says "nothing else" (as "changes nothing else", "touches nothing
  else").
- Neither the §11 block nor the adapter says two: no "two replacements",
  "two exact replacements", "two places", "two exact places", "two edits",
  "two changes".
- No sentence of the §11 block tells a run to change the home, the list,
  the card, the footer or a stamp: a sentence where "replace", "edit",
  "update", "rewrite", "retype", "change" or "put back" comes within a few
  words before "stamp", "home", "list", "card" or "footer", or one of
  those words comes before "is/are replaced, edited, updated, rewritten,
  changed", fails unless the sentence also holds a negation (no, not,
  never, nothing, none, without, untouched, unchanged).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ONE = re.compile(r"\b(one|a single|single)\b(\s+\w+){0,3}?\s+(insertion|insert|replacement|edit)s?\b", re.I)
NOTHING_ELSE = re.compile(r"\bnothing else\b", re.I)
TWO = re.compile(r"\btwo\s+(exact\s+)?(replacements?|places|edits|changes|insertions)\b", re.I)
TARGET = r"(stamp|home|list|card|footer)"
EDIT_BEFORE = re.compile(r"\b(replac\w*|edit\w*|updat\w*|rewrit\w*|retyp\w*|chang\w*|put(?:ting|s)? back)\b[^.;:]{0,40}?\b" + TARGET + r"\b", re.I)
EDIT_AFTER = re.compile(r"\b" + TARGET + r"\b[^.;:]{0,30}?\b(is|are|gets?)\s+(replaced|edited|updated|rewritten|changed|retyped)\b", re.I)


def run(root):
    block = h.rules_block(root)
    adapter = h.read(root, h.ADAPTER)
    errors = []
    if not ONE.search(block):
        errors.append(f"{h.RULES} §11 (Adding an edition on a Claude Artifact) does not describe one insertion or replacement")
    if not NOTHING_ELSE.search(block):
        errors.append(f"{h.RULES} §11 (Adding an edition on a Claude Artifact) does not say it changes nothing else")
    for name, text in ((f"{h.RULES} §11", block), (h.ADAPTER, adapter)):
        for m in TWO.finditer(text):
            errors.append(f"{name} still describes two: {m.group(0)!r}")
    for s in h.sentences(block):
        m = EDIT_BEFORE.search(s) or EDIT_AFTER.search(s)
        if m and not h.NEG.search(s):
            errors.append(f"{h.RULES} §11 has a step that edits the home, list, card, footer or stamp "
                          f"({m.group(0)!r}): {s[:140]!r}")
    return errors


if __name__ == "__main__":
    h.main(run)
