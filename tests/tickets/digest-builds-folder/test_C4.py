"""C4: docs read back: the setup guide and the FAQ no longer tell the reader
to type setup again to recover a missing data folder or configuration.md.

Reads docs/setup-guide.md and docs/faq.md, HTML comments removed. A unit is
a table row (its cells read together, so a FAQ problem and its fix are one
unit) or a sentence of any other block.
Asserts:
 1. no unit pairs a setup command (`/ci-system-setup`, "set up competitive
    intelligence system", `continue setup`, or run, type, start or write
    setup) with a recovery word: again, re-run, rerun, data folder,
    configuration.md, picks up where, left off, goes on from there,
    partway; unless every setup command in it is negated just
    before it ("no need to type `/ci-system-setup` again" passes). A unit
    whose only setup command is the first instruction to start setup, with
    no recovery word, is not read. So the FAQ row "A run stops because
    configuration.md or the data folder is missing" may stay only once it
    no longer sends the reader to setup;
 2. one of the two docs says the run builds what is missing: a unit where
    the digest or a run (not setup) builds, creates or offers to build the
    data folder, configuration.md or what is missing.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CMD = re.compile(r"/ci-system-setup|set up competitive intelligence system|\bcontinue setup\b"
                 r"|\b(run|runs|type|types|start|starts|write|writes)\s+(the\s+)?setup\b(?!\s*(test|gaps?|inputs?)\b)", re.I)
RECOVER = re.compile(r"\bagain\b|\bre-?run\b|\bdata folder\b|configuration\.md|\bpicks? up where\b|\bleft off\b"
                     r"|\bgoes on from there\b|\bpartway\b|\bpart way\b", re.I)
RUN_BUILDS = re.compile(r"\b(digest|run|runs)\b(?P<gap>[^.|]{0,120}?)\b(builds?|creates?|offers? to (build|create))\b"
                        r"[^.|]{0,80}(data folder|folder|configuration\.md|what is missing|missing)", re.I)


def units(text):
    out = []
    for _, b in h.blocks(text):
        if b.startswith("|"):
            if re.match(r"^\|[\s:|-]+\|?$", b):
                continue
            out.append(b)
        else:
            out.extend(h.sentences(b))
    return out


def run():
    problems = []
    builds = False
    for rel in (h.GUIDE, h.FAQ):
        text = h.read(rel)
        for u in units(text):
            low = u.lower()
            cmds = list(CMD.finditer(low))
            if cmds and RECOVER.search(low) and not all(h.negated(low, m.start()) for m in cmds):
                problems.append(f"{rel} sends the reader to setup again: {u[:220]}")
            for m in RUN_BUILDS.finditer(low):
                if not re.search(r"\bsetup\b", m.group("gap")) and not h.negated(low, m.start(3)):
                    builds = True
    if not builds:
        problems.append(f"neither {h.GUIDE} nor {h.FAQ} says the digest builds a missing data folder or configuration.md")
    return problems


if __name__ == "__main__":
    h.finish(run)
