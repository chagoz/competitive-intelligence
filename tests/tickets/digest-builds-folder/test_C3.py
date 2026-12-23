"""C3: a data folder that exists but is misshaped still stops as today, and
nothing is overwritten.

Asserts, in skills/weekly-digest/SKILL.md (HTML comments removed):
 1. a sentence still stops the run on a misshaped store: "misshaped" (or
    "missing a column", "set up differently") and stop, stops or stopped,
    not negated just before it ("no longer stops" is no stop);
 2. a build passage (harness.py) keeps misshaped stores out of the build:
    one sentence of its region names a misshaped store ("misshaped",
    "missing a column", "missing columns", "set up differently" or "wrong
    shape") and a stop (stop, stops, stopped) that is not negated;
 3. the build overwrites nothing: its region says so (never overwrites,
    rewrites, replaces, edits, changes, touches, moves or deletes; only adds
    or creates what is missing; is never or not overwritten; leaves it
    untouched or as it is), or it builds through setup Phase 2 Part A
    (setup named within a few words of Phase 2 or Part A) and Part A in
    skills/ci-system-setup/SKILL.md still says so;
 4. no build passage says the build replaces, overwrites, rewrites or
    resets anything: a word starting with replac, overwrit, rewrit or reset
    fails unless negated just before it (not, never, no longer, nothing,
    without), even when the passage names setup Part A.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

STOP = re.compile(r"\bstop(s|ped)?\b", re.I)
MISSHAPED = re.compile(r"misshaped|missing (a )?columns?|set up differently|wrong shape", re.I)
NOTOUCH = re.compile(
    r"\bnever\b[^.]{0,40}\b(overwrit|rewrit|replac|edit|chang|touch|mov|delet)\w*"
    r"|\bonly (adds?|creates?|builds?|writes?)\b[^.]{0,40}\bmissing\b"
    r"|\b(is|are|gets?) (never|not) (overwritten|rewritten|replaced|touched|changed|edited)"
    r"|\bnothing\b[^.]{0,40}\b(is|gets) (overwritten|rewritten|replaced|touched|changed)"
    r"|\bleaves?\b[^.]{0,60}\b(untouched|as (it is|they are))", re.I)
CLOBBER = re.compile(r"\b(replac|overwrit|rewrit|reset)\w*", re.I)
NEG = re.compile(r"(\bnot\b|n['’]t\b|\bnever\b|\bno longer\b|\bnothing\b|\bwithout\b|\bneither\b|\bnor\b)")
SETUP_PLAN = re.compile(r"(ci-system-setup|\bsetup\b)[^.]{0,80}\b(phase 2|part a)\b|\b(phase 2|part a)\b[^.]{0,80}(ci-system-setup|\bsetup\b)", re.I)


def negated(low, start, words=4):
    before = re.split(r"[,;:.()\[\]|]", low[:start])[-1]
    return bool(NEG.search(" ".join(before.split()[-words:])))


def misshaped_stops(text):
    """True when one sentence names a misshaped store and a stop not negated."""
    for s in h.sentences(text):
        low = s.lower()
        if MISSHAPED.search(low) and any(not negated(low, m.start()) for m in STOP.finditer(low)):
            return True
    return False


def clobbers(text):
    """Sentences that say the build replaces, overwrites, rewrites or resets."""
    out = []
    for s in h.sentences(text):
        low = s.lower()
        if any(not negated(low, m.start()) for m in CLOBBER.finditer(low)):
            out.append(s)
    return out


def run():
    weekly = h.read(h.WEEKLY)
    problems = []
    if not any(misshaped_stops(b) for _, b in h.blocks(weekly)):
        problems.append(f"{h.WEEKLY} no longer stops the run on a misshaped store")
    regions = h.build_regions(weekly)
    if not regions:
        problems.append(f"{h.WEEKLY} has no passage that builds the data folder or configuration.md")
        return problems
    part_a = h.section(h.read(h.SETUP), r"^Part A\b") or ""
    part_a_ok = bool(NOTOUCH.search(" ".join(part_a.split())))
    keeps_out = [r for _, r in regions if misshaped_stops(r)]
    if not keeps_out:
        problems.append(f"{h.WEEKLY}: no build passage says a misshaped store still stops the run instead of being built "
                        "around. Passage: " + regions[0][1][:300])
    no_overwrite = [r for _, r in regions if NOTOUCH.search(r) or (SETUP_PLAN.search(r) and part_a_ok)]
    if not no_overwrite:
        problems.append(f"{h.WEEKLY}: no build passage says it overwrites nothing that exists (in its own words, "
                        "or by building through setup Phase 2 Part A, which says so)")
    for _, r in regions:
        for s in clobbers(r):
            problems.append(f"{h.WEEKLY}: a build passage says the build replaces or overwrites: {s[:220]}")
    return problems


if __name__ == "__main__":
    h.finish(run)
