"""C1: the docs say a scheduled run sends a phone notification, then waits
for the pick in the task's own conversation in the Claude project, and
that you reply there.

Asserts, over the docs (README.md and docs/*.md, minus history.md and
checks.md, HTML comments removed):
 1. some passage says it: a unit naming a scheduled run or task, plus the
    next three units under the same heading, together hold
    - a notification (notification, notify, push or alert, not negated:
      "you get no notification" does not count),
    - a wait (waits, pauses, holds, stops at the gate),
    - the task's own conversation (its / the task's / that / the same /
      own ... conversation, chat or thread, or "the conversation the (or
      your) (scheduled) task opened / started / runs in"; "this chat" does
      not count),
    - the Claude project (the word project),
    - a reply (reply, answer or respond);
 2. no sentence still says a scheduled run never writes the page, the
    digest or the edition (docs/skills-index.md said "it never writes the
    page or posts to Slack" on 2.24.0), unless the sentence bounds it with
    until, before, unless, once or after (the write pass runs in that
    same conversation once you pick).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SCHED = re.compile(r"\bschedul", re.I)
NOTIF = re.compile(r"\bnotif\w*|\bpush\b|\balert\b", re.I)
WAIT = re.compile(r"\bwait\w*|\bpaus\w*|\bholds?\b|\bstops? at the (human )?gate", re.I)
CONV = re.compile(r"\b(its|task['’]s|that|the same|own)\s+(own\s+)?(\w+\s+)?(conversation|chat|thread)\b"
                  r"|\bthe (conversation|chat|thread) (the|your) (scheduled )?task (opened|opens|started|starts|runs in|ran in)\b",
                  re.I)
PROJECT = re.compile(r"\bproject\b", re.I)
REPLY = re.compile(r"\b(reply|replies|replying|answer|answers|respond|responds)\b", re.I)
NEVER_WRITES = re.compile(r"\b(never|not|n['’]t)\s+(\w+\s+){0,2}(write|writes|writing)\b", re.I)
WRITTEN_THING = re.compile(r"\b(page|digest|edition|review)\b", re.I)
BOUND = re.compile(r"\b(until|before|unless|once|after)\b", re.I)

PARTS = [("a notification", NOTIF), ("a wait", WAIT), ("the task's own conversation", CONV),
         ("the Claude project", PROJECT), ("that you reply", REPLY)]


def found(low, rx):
    return any(not h.negated(low, m.start()) for m in rx.finditer(low))


def run():
    problems = []
    best = None
    ok = False
    for rel, text in h.docs():
        us = h.text_units(text)
        for i, (head, t) in enumerate(us):
            if not SCHED.search(t):
                continue
            window = [t] + [u for hd, u in us[i + 1:i + 4] if hd == head]
            low = " ".join(window).lower()
            missing = [name for name, rx in PARTS if not found(low, rx)]
            if not missing:
                ok = True
                break
            if best is None or len(missing) < len(best[2]):
                best = (rel, head, missing, t)
        for _, t in h.text_units(text):
            for s in h.sentences(t):
                if SCHED.search(s) and NEVER_WRITES.search(s) and WRITTEN_THING.search(s) \
                        and not BOUND.search(s):
                    problems.append(f"{rel}: still says a scheduled run never writes, though the write "
                                    f"pass runs in that conversation once you pick: {s[:220]}")
    if not ok:
        if best is None:
            problems.append("no doc passage on a scheduled run at all")
        else:
            problems.append(f"no doc passage says a scheduled run notifies you, then waits for the pick in "
                            f"the task's own conversation in the project, and that you reply there. Closest "
                            f"({best[0]}, under '{best[1]}') misses: " + ", ".join(best[2])
                            + f". Passage: {best[3][:240]}")
    return problems


if __name__ == "__main__":
    h.finish(run)
