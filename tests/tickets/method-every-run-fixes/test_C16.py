"""C16 (S12): a quiet week does not empty a competitor profile's What
changed. The previous items stay until a run writes new ones, and move to
Earlier changes only then.

Reads <pr_root>/templates/competitor-profile-template.md, the paragraph
starting "**What changed.**":
- no sentence says a run with nothing new leaves the section empty
  ("nothing changed", "nothing new", "quiet" or "no change" together with
  "no item", "empty", "holds nothing", "blank", "cleared" or "emptied"; a
  sentence with "never", "not", "no longer" or "n't" denies it and passes);
- a sentence keeps the previous items ("stay", "remain", "kept", "keep",
  "stand", "carried over", "left in place") until a run writes new ones
  ("until", "till", "only when", "only once", "only then");
- a sentence moves them to Earlier changes only when new items are written
  ("earlier changes" with "new item", "new ones", "writes new", "only",
  "until" or "when a run writes").
Reads the whole profile template, rules/operating-rules.md and
skills/weekly-digest/SKILL.md: no sentence that names What changed says a
quiet run leaves it empty (same word pairs as above).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

QUIET = ["nothing changed", "nothing new", "quiet", "no change", "no new"]
EMPTY = ["no item", "empty", "holds nothing", "blank", "cleared", "emptied",
         "nothing in it", "left bare"]
KEEP = ["stay", "remain", "kept", "keep", "stand", "carried over", "carry over",
        "left in place", "left as"]
UNTIL = ["until", "till", "only when", "only once", "only then"]
MOVE_WHEN = ["new item", "new ones", "writes new", "only", "until", "when a run writes"]


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def sentences(s):
    return [x.lower() for x in re.split(r"(?<=[.!?])\s+", " ".join(s.split()))]


def says_empty(s):
    if re.search(r"\b(never|not|no longer)\b|n't", s):
        return False
    return any(q in s for q in QUIET) and any(e in s for e in EMPTY)


def main():
    if len(sys.argv) != 2:
        print("usage: test_C16.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        prof = read(root, "templates/competitor-profile-template.md")
        orules = read(root, "rules/operating-rules.md")
        skill = read(root, "skills/weekly-digest/SKILL.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    paras = [p for p in re.split(r"\n\s*\n", prof) if p.lstrip().startswith("**What changed.**")]
    if len(paras) != 1:
        print(f"FAIL\n- expected one '**What changed.**' paragraph in the profile template, found {len(paras)}")
        return 1
    sents = sentences(paras[0])
    for s in sents:
        if says_empty(s):
            errors.append(f"What changed still empties on a quiet run: '{s[:160]}'")
    if not any(any(k in s for k in KEEP) and any(u in s for u in UNTIL) for s in sents):
        errors.append("What changed does not say the previous items stay until a run writes new ones")
    if not any("earlier changes" in s and any(w in s for w in MOVE_WHEN) for s in sents):
        errors.append("What changed does not move the previous items to Earlier changes only when new ones are written")
    seen = {s for s in sents if says_empty(s)}
    for name, text in (("competitor-profile-template.md", prof), ("operating-rules.md", orules), ("SKILL.md", skill)):
        for s in sentences(text):
            if "what changed" in s and says_empty(s) and s not in seen:
                seen.add(s)
                errors.append(f"{name} still says a quiet run leaves What changed empty: '{s[:160]}'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
