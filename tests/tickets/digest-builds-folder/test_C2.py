"""C2: with any of the four setup documents missing, the run still stops
and sends the person to setup.

Asserts, in skills/weekly-digest/SKILL.md (HTML comments removed):
 1. one block (paragraph, list item or table row) says the run stops
    (stop, stops, stopped) when a setup document is missing (missing,
    absent, not there, not written, not found), names the documents setup
    Step 0 checks (about-us, competitor-list and watch-list each by name,
    or the word four or all next to documents or files, or setup's
    documents), and sends the person to setup: ci-system-setup, "set up
    competitive intelligence system", or setup after run, start, type,
    open, back to, to or through (the setup test, gaps, inputs and note are
    not read as setup).
Voice is not required: an empty or missing voice.md is not wrong
(weekly-digest Phase 2 Step 1), so a block that exempts voice passes.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

STOP = re.compile(r"\bstop(s|ped)?\b", re.I)
MISSING = re.compile(r"\bmissing\b|\babsent\b|\bnot there\b|\bnot (yet )?written\b|\bnot found\b|\bdoes not exist\b", re.I)
TO_SETUP = re.compile(r"ci-system-setup|set up competitive intelligence system|"
                      r"\b(run|runs|running|start|starts|type|open|back to|to|through)\s+(the\s+)?setup\b"
                      r"(?!\s*(test|gaps?|inputs?|note|message)\b)(?!['’]s)", re.I)


def run():
    weekly = h.read(h.WEEKLY)
    found = []
    near = []
    for head, b in h.blocks(weekly):
        if b.startswith("#"):
            continue
        if STOP.search(b) and MISSING.search(b) and h.names_four(b):
            near.append(b)
            if TO_SETUP.search(b):
                found.append(b)
    if not found:
        msg = (f"{h.WEEKLY}: no block says that a missing setup document (about-us, competitor-list "
               "or watch-list) stops the run and sends the person to setup")
        if near:
            msg += ". Closest: " + near[0][:300]
        return [msg]
    return []


if __name__ == "__main__":
    h.finish(run)
