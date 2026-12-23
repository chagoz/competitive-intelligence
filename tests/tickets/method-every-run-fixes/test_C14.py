"""C14 (S19): once the 💬 intent is chosen, the per-edition lines for the
other intents show under the post options, as slack-message-template.md
says; SKILL.md no longer defers them to Phase 3.

Reads <pr_root>/skills/weekly-digest/SKILL.md, the step that shows the
post options: "### Step n, the short version" (up to the next "### "
heading), its fenced message templates left out. It was "### Step 2, the
hook message" until the owner's decision in first-digest-result-first
(2.37.0) removed the hook: the post options are now the short version,
right after the result.
- no sentence names the intent lines ("intent line") together with "wait",
  "phase 3" or "improvements message";
- a sentence names the intent lines (or "for this edition only") with
  "under the options", "under the post options", "below the options" or
  "after the options", and none of the deferral words above.
Reads <pr_root>/templates/slack-message-template.md: no sentence that names
the weekly digest also defers the intent lines ("intent lines" with
"wait" or "improvements message"); the ask itself may still wait.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

DEFER = ["wait", "phase 3", "improvements message"]
UNDER = ["under the options", "under the post options", "below the options",
         "after the options", "under the drafts", "under them"]


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def sentences(s):
    return [x.lower() for x in re.split(r"(?<=[.!?])\s+", " ".join(s.split()))]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C14.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        skill = read(root, "skills/weekly-digest/SKILL.md")
        sl = read(root, "templates/slack-message-template.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    m = re.search(r"(?ms)^### Step \d+, the short version[^\n]*\n(.*?)(?=^### )", skill)
    if not m:
        print("FAIL\n- SKILL.md has no '### Step n, the short version' section")
        return 1
    # The step's message templates are fenced; their silence line ("nothing
    # waits on it") is not a sentence about the intent lines, so only the
    # step's prose is read.
    sents = sentences(re.sub(r"(?ms)^```.*?^```[^\n]*$", " ", m.group(1)))
    for s in sents:
        if "intent line" in s and any(d in s for d in DEFER):
            errors.append(f"the short version step still defers the intent lines: '{s[:160]}'")
    if not any(("intent line" in s or "for this edition only" in s) and any(u in s for u in UNDER)
               and not any(d in s for d in DEFER) for s in sents):
        errors.append("the short version step does not show the other intents' per-edition lines under the post options once the intent is chosen")
    for s in sentences(sl):
        if "weekly digest" in s and "intent lines" in s and re.search(r"wait|improvements message", s):
            errors.append(f"slack-message-template.md still defers the intent lines in the weekly digest: '{s[:160]}'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
