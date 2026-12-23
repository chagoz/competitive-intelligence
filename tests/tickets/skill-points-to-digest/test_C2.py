"""C2: the message a skill sends when the data folder does not exist follows
the operator message rules. The cold read is a review step (criteria.md);
this test checks what a count can settle.

For each message C1 finds (harness.skill_messages: the fenced block the stop
passage of the monthly reality check, the mission or the competitor profile
setup leads to; a shared message is checked once), asserts:
 1. scripts/check-messages.py, run on a capture holding that message alone,
    exits 0 (M1 to M17, the count checks);
 2. every emoji in it has a row under THE EMOJI SYSTEM in
    rules/language-guidelines.md (check-messages.py's own emoji list);
 3. its first line is bold and names the data folder (M1: says what
    happened);
 4. it holds `run competitive digest` in backticks, as a thing to write.
With no message found, it fails.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run():
    problems = []
    found = {}
    for name, rel in h.SKILLS.items():
        msgs = h.skill_messages(rel)
        if not msgs:
            problems.append(f"{rel}: no message for a missing data folder holding `run competitive digest`")
        for where, msg in msgs:
            found.setdefault(msg, where)
    if not found:
        return problems
    mod = h.load_check()
    allowed = mod.emoji_list(h.root())
    if not allowed:
        problems.append("no emoji list under THE EMOJI SYSTEM in rules/language-guidelines.md")
    for msg, where in found.items():
        code, out = h.run_check(msg)
        if code != 0:
            fails = [l.strip() for l in out.splitlines() if "FAIL" in l]
            problems.append(f"{where}: the message fails scripts/check-messages.py (exit {code}): "
                            + "; ".join(fails[:4]))
        bad = mod.emoji_faults(msg, allowed) if allowed else []
        if bad:
            problems.append(f"{where}: emoji not on the emoji list: {' '.join(bad)}")
        first = next((l.strip() for l in msg.splitlines() if l.strip()), "")
        if not first.startswith("**") or not re.search(r"data folder", first, re.I):
            problems.append(f"{where}: the first line is not a bold line naming the data folder: {first[:80]!r}")
        if not h.points(msg):
            problems.append(f"{where}: does not hold `run competitive digest` to write")
    return problems


if __name__ == "__main__":
    h.finish(run)
