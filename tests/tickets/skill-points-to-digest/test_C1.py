"""C1: run first with no data folder, the monthly reality check, a mission
and a new competitor profile each stop with one message that says what to
do next: write `run competitive digest`. This test reads the rule; the live
runs are the kit's (C4).

Asserts, for each of skills/monthly-reality-check, skills/competitive-mission
and skills/competitor-profile-setup SKILL.md (HTML comments removed):
 1. one stop passage (harness.py: a unit naming the data folder and an
    absence, plus the next four units of its section) holds a stop word
    and `run competitive digest` (in backticks, not negated);
 2. that passage leads to one message: a fenced block in its region holding
    `run competitive digest`, or, when the passage names a file (such as
    operating-rules.md, operator-message-blocks.md or weekly-digest), a
    fenced block in that file holding `run competitive digest` and the data
    folder;
 3. the skill never builds the folder itself: no sentence of the region
    holds a build word (not negated) and the word folder without naming the
    digest;
 4. no sentence still says to stop and name the field and value tried for
    a data folder that is missing, unless it names the digest;
 5. no sentence sends a misshaped store to `run competitive digest` (a
    misshaped store keeps its stop, operating-rules.md §11);
 6. the skill still stops on a misshaped store: a unit names misshaped
    with a stop word or operating-rules.md §11.
And in skills/weekly-digest/SKILL.md:
 7. a missing setup document still stops the digest and sends the person
    to setup (so pointing to the digest is right in that case too).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FIELD = re.compile(r"name (the|its) field|exact value", re.I)
FOLDER_PRESENT = re.compile(r"data folder\W{0,3}\s*(exists|is there|resolves)", re.I)
TO_SETUP = re.compile(r"ci-system-setup|set up competitive intelligence system|\b(to|back to|run|start)\s+setup\b", re.I)
CORE = re.compile(r"about-us|competitor-list|watch-list|setup['’]s documents|setup document", re.I)


def check_skill(name, rel):
    text = h.read(rel)
    problems = []
    regions = h.stop_regions(text)
    good = None
    best = None
    for head, region in regions:
        joined = " ".join(t for k, t in region if k == "text")
        missing = []
        low = joined.lower()
        if not any(not h.negated(low, m.start()) for m in h.STOP.finditer(low)):
            missing.append("says the run stops")
        if not h.points(joined + " " + " ".join(t for k, t in region if k == "fence")):
            missing.append("points to `run competitive digest`")
        for s in h.sentences(joined):
            sl = s.lower()
            if "folder" in sl and "digest" not in sl and \
                    any(not h.negated(sl, m.start()) for m in h.BUILD.finditer(sl)):
                missing.append("never builds the folder itself, but: " + s[:140])
                break
        if not missing:
            good = (head, region)
            break
        if best is None or len(missing) < len(best[1]):
            best = (head, missing, joined)
    if good is None:
        if not regions:
            problems.append(f"{rel}: no passage on a missing data folder")
        else:
            problems.append(f"{rel}: no passage on a missing data folder stops and points to "
                            f"`run competitive digest`; the closest (under '{best[0]}') misses: "
                            + "; ".join(best[1]) + f". Passage: {best[2][:260]}")
    elif not h.skill_messages(rel):
        problems.append(f"{rel}: the stop on a missing data folder leads to no message (a fenced block holding "
                        "`run competitive digest`, in its region or in a file it names)")
    for _, kind, t in h.units(text):
        if kind != "text":
            continue
        for s in h.sentences(t):
            if "data folder" in s.lower() and h.ABSENT.search(s) and FIELD.search(s) \
                    and "digest" not in s.lower() and not FOLDER_PRESENT.search(s):
                problems.append(f"{rel}: still stops on a missing data folder by naming the field, "
                                f"with no next step: {s[:200]}")
            if h.MISSHAPED.search(s) and h.points(s):
                problems.append(f"{rel}: sends a misshaped store to `run competitive digest`: {s[:200]}")
    if not any(kind == "text" and re.search(r"misshaped", t, re.I)
               and (h.STOP.search(t) or "§11" in t) for _, kind, t in h.units(text)):
        problems.append(f"{rel}: no longer says what a misshaped store stops (operating-rules.md §11)")
    return problems


def run():
    problems = []
    for name, rel in h.SKILLS.items():
        problems += check_skill(name, rel)
    weekly = h.read(h.WEEKLY)
    if not any(kind == "text" and h.STOP.search(t) and re.search(r"\bmissing\b", t, re.I)
               and CORE.search(t) and TO_SETUP.search(t) for _, kind, t in h.units(weekly)):
        problems.append(f"{h.WEEKLY}: a missing setup document no longer stops the digest and sends to setup")
    return problems


if __name__ == "__main__":
    h.finish(run)
