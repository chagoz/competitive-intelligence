"""C1: with the four setup documents present and no data folder, the weekly
digest offers to build the folder, builds it on one yes, then runs the
first digest. This test reads the rule; the live run is the kit's.

Asserts, in skills/weekly-digest/SKILL.md (HTML comments removed), that one
build passage (harness.py: a block with a build word that is not negated
and the data folder, configuration.md or "what is missing", plus the next
four blocks of its section) does all of these:
 1. names the case: setup's documents ("four ... documents/files",
    "setup's documents", "setup documents", or about-us, competitor-list
    and watch-list each by name);
 2. asks one yes before creating: yes, confirm, confirmation or approve,
    and one of before, until, once, wait, after, asks, offers;
 3. builds from setup's plan: names setup (or ci-system-setup) within a
    few words of "Phase 2" or "Part A"; when the folder list lives only in
    docs/data-contract.md or another file, it names that file instead;
 4. goes on afterwards: then, after or once, followed in the same sentence
    by research, search, Step 1, Phase 1, goes on, carries on, continues or
    the first digest; or "proceeds/runs/goes on/carries on/continues as
    usual", or "then runs";
 5. never sends the person to type setup again: no sentence of it holds a
    setup command (`/ci-system-setup`, `continue setup`, run, type, start
    or write setup, back to setup, setup again) that is not negated just
    before it, unless that sentence is the case of a setup document being
    missing (C2's case).
And:
 6. one owner for the folder list: docs/data-contract.md may hold the
    layout; besides it, at most one block under skills/, rules/ and
    templates/ lists seven or more of the plan's paths (profiles/,
    stories/, outputs/..., the six tracker CSVs), and no build passage
    names more than four of them;
 7. Step 5.2 (the stop before the pick) points to the build: its section
    holds a word starting with "build".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

YES = re.compile(r"\b(yes|confirm\w*|approv\w*)\b", re.I)
BEFORE = re.compile(r"\b(before|until|once|wait\w*|after|asks?|offers?)\b", re.I)
SETUP_PLAN = re.compile(r"(ci-system-setup|\bsetup\b)[^.]{0,80}\b(phase 2|part a)\b|\b(phase 2|part a)\b[^.]{0,80}(ci-system-setup|\bsetup\b)", re.I)
GOES_ON = re.compile(r"\b(then|after\w*|once)\b[^.]{0,160}\b(research\w*|search\w*|step 1|phase 1|goes on|go on|carries on|continues|first digest)\b"
                     r"|\b(proceeds?|runs?|goes on|go on|carries on|continues?)\s+as usual\b|\bthen runs?\b", re.I)
SETUP_CMD = re.compile(r"/ci-system-setup|\bcontinue setup\b|\bback to setup\b|\bsetup again\b"
                       r"|\b(run|runs|running|type|types|typing|start|starts|write|writes|re-?runs?)\s+(the\s+)?setup\b"
                       r"(?!\s*(test|gaps?|inputs?|note|message|documents?|phase 2|part a)\b)(?!['’]s)", re.I)
DOC = r"(documents?|about-us(\.md)?|competitor-list(\.md)?|watch-list(\.md)?|voice(\.md)?)"
DOC_MISSING = re.compile(DOC + r"`?\s+(\S+\s+){0,2}?(is|are)\s+(missing|absent|not there|not (yet )?written|not found)"
                         r"|\bmissing\s+(setup\s+)?" + DOC, re.I)


def sends_to_setup(region):
    """Sentences of the region that send the person to type setup again."""
    out = []
    for s in h.sentences(region):
        low = s.lower()
        cmds = [m for m in SETUP_CMD.finditer(low) if not h.negated(low, m.start())]
        if cmds and not DOC_MISSING.search(low):
            out.append(s)
    return out


def run():
    weekly = h.read(h.WEEKLY)
    problems = []
    owners = h.plan_owners()
    others = sorted({f for f, _ in owners if f != h.CONTRACT})
    n_others = sum(1 for f, _ in owners if f != h.CONTRACT)
    if n_others > 1:
        problems.append(f"the folder list (7+ of the plan's paths in one block) should have one owner besides "
                        f"{h.CONTRACT}; found {n_others} under skills/, rules/ and templates/: {', '.join(others)}")
    if n_others == 1:
        owner = others[0]
    elif n_others == 0 and any(f == h.CONTRACT for f, _ in owners):
        owner = h.CONTRACT
    elif n_others == 0:
        problems.append(f"no file holds the folder list (7+ of the plan's paths in one block)")
        owner = h.SETUP
    else:
        owner = h.SETUP

    regions = h.build_regions(weekly)
    if not regions:
        problems.append(f"{h.WEEKLY} has no passage that builds the data folder or configuration.md")
    else:
        best, best_missing = None, None
        for head, reg in regions:
            missing = []
            if not h.names_four(reg):
                missing.append("names the case of setup's documents present")
            if not (YES.search(reg) and BEFORE.search(reg)):
                missing.append("asks one yes before creating")
            if owner == h.SETUP:
                if not SETUP_PLAN.search(reg):
                    missing.append("builds from setup's plan (setup Phase 2, Part A)")
            else:
                base = os.path.basename(owner)
                if base not in reg:
                    missing.append(f"builds from the plan's owner, {owner}")
            if not GOES_ON.search(reg):
                missing.append("goes on to research and the first digest afterwards")
            again = sends_to_setup(reg)
            if again:
                missing.append("sends the person to type setup again: " + again[0][:160])
            used = [n for n in h.PLAN_NAMES if n in reg]
            if len(used) > 4:
                missing.append(f"copies the folder list: it names {len(used)} of the plan's paths ({', '.join(used)})")
            if best_missing is None or len(missing) < len(best_missing):
                best, best_missing = (head, reg), missing
        if best_missing:
            problems.append(f"{h.WEEKLY}: no build passage covers the whole rule; the closest (under "
                            f"'{best[0]}') misses: " + "; ".join(best_missing) + f". Passage: {best[1][:300]}")
    if owner != h.SETUP:
        setup = h.read(h.SETUP)
        if os.path.basename(owner) not in setup:
            problems.append(f"{h.SETUP} does not point to the folder list's owner, {owner}")
    s52 = h.section(weekly, r"^Step 5\.2\b")
    if s52 is None:
        problems.append(f"{h.WEEKLY} has no Step 5.2")
    elif not re.search(r"\bbuild", s52, re.I):
        problems.append(f"{h.WEEKLY}: Step 5.2 still stops on a missing data folder or configuration.md "
                        "with no word on building it")
    return problems


if __name__ == "__main__":
    h.finish(run)
