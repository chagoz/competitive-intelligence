"""C4: the data folder settings file template (your-workspace/
configuration.md) no longer lists setup steps that do not exist.

On 2.24.0 its Setup Progress table lists "4. First competitor evidence
batch" and "5. Suggest cadence, walk through scheduling". Setup
(skills/ci-system-setup/SKILL.md) does neither: Phase 2 never adds an
evidence source, and setup never suggests a cadence or walks through
scheduling (you create the scheduled tasks yourself, per the setup guide).

Asserts, on your-workspace/configuration.md (HTML comments removed):
 1. the file is still there and still has its Scheduled tasks section;
 2. no line names an evidence batch;
 3. no Setup Progress row, and no line that names setup or a step
    (setup, step), says it suggests, proposes, recommends, picks or
    chooses a cadence or a schedule, or walks you through scheduling
    (other notes, such as "Pick a cadence your team can read", are fine);
 4. if a Setup Progress section is kept, none of its rows names evidence,
    a cadence or scheduling.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CONFIG = "your-workspace/configuration.md"
BATCH = re.compile(r"\bevidence\s+batch", re.I)
SUGGEST = re.compile(r"\b(suggest|propos|recommend|pick|choos)\w*\s+(a\s+|the\s+|your\s+)?(cadence|schedul\w*)", re.I)
WALK = re.compile(r"\bwalk\w*\s+(you\s+)?through\s+(the\s+)?(scheduling|schedul\w*|cadence)", re.I)
STEP_WORDS = re.compile(r"\bevidence\b|\bcadence\b|\bschedul", re.I)
SETUP_LINE = re.compile(r"\bsetup\b|\bstep\b", re.I)


def run():
    text = h.read(CONFIG)
    problems = []
    if not re.search(r"^#+\s+Scheduled tasks", text, re.I | re.M):
        problems.append(f"{CONFIG}: the Scheduled tasks section is gone")
    in_rows = False
    for n, line in enumerate(text.splitlines(), 1):
        hm = re.match(r"^\s*#+\s+(.*)$", line)
        if hm:
            in_rows = bool(re.search(r"setup progress", hm.group(1), re.I))
        progress_row = in_rows and line.strip().startswith("|")
        if BATCH.search(line):
            problems.append(f"{CONFIG}:{n}: names an evidence batch step setup does not take: {line.strip()[:160]}")
        if (progress_row or SETUP_LINE.search(line)) and (SUGGEST.search(line) or WALK.search(line)):
            problems.append(f"{CONFIG}:{n}: says setup suggests a cadence or walks through scheduling, which "
                            f"it does not: {line.strip()[:160]}")
    in_progress = False
    for head, kind, t in h.units(text):
        if kind == "heading":
            in_progress = bool(re.search(r"setup progress", head, re.I))
            continue
        if in_progress and kind == "text" and t.startswith("|") and STEP_WORDS.search(t):
            row = t[:160]
            if not any(row in p for p in problems):
                problems.append(f"{CONFIG}: a Setup Progress row names a step setup does not take: {row}")
    return problems


if __name__ == "__main__":
    h.finish(run)
