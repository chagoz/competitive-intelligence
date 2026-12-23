"""C4 (S04): rules/operating-rules.md agrees with SKILL.md on when the post
options come.

The criterion first placed the post options in the write run's first
message, the hook. The owner's decision in first-digest-result-first
(2.37.0) removed the hook step: Phase 2 is read the writing layer, draft,
pre-flight, write, the result, the short version, missing profiles, and
the post options (the short version) come right after the result, since
each option links the edition. The test now checks that both files say
this, and that neither keeps the old order.

Reads <pr_root>/rules/operating-rules.md:
- no sentence names "the hook" or a "hook message", and none says "then
  Slack options";
- the paragraph starting "**The gate is a stop, not a checkpoint.**" still
  names the post options and still holds the gate (names the human or the
  operator and "confirm"), and one of its sentences names the post options
  or the short version together with "after the result".
Reads <pr_root>/skills/weekly-digest/SKILL.md, Phase 2 (from "## Phase 2"
to "## Phase 3"):
- no step heading names the hook ("### Step n, the hook message");
- a "### Step n, the result" heading comes before a "### Step m, the short
  version" heading (n < m), and the short version step says "after the
  result".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def main():
    if len(sys.argv) != 2:
        print("usage: test_C4.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        ops = read(root, "rules/operating-rules.md")
        skill = read(root, "skills/weekly-digest/SKILL.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    flat = " ".join(ops.split())
    if re.search(r"then (the )?slack options", flat, re.I):
        errors.append("operating-rules.md still says 'then Slack options'")
    sents = re.split(r"(?<=[.!?])\s+", flat)
    for sent in sents:
        if re.search(r"\bthe hook\b|\bhook message", sent, re.I):
            errors.append(f"operating-rules.md still names the hook, which the owner's decision removed: '{sent[:160]}'")
    paras = [p for p in re.split(r"\n\s*\n", ops) if p.lstrip().startswith("**The gate is a stop, not a checkpoint.**")]
    if len(paras) != 1:
        errors.append(f"expected one paragraph starting '**The gate is a stop, not a checkpoint.**', found {len(paras)}")
    else:
        p = " ".join(paras[0].split()).lower()
        if "options" not in p:
            errors.append("the gate paragraph no longer names the post options")
        if "confirm" not in p or not re.search(r"human|operator", p):
            errors.append("the gate paragraph no longer holds the gate (the human confirms the selection)")
        if not any(re.search(r"post options|short version", x) and "after the result" in x
                   for x in re.split(r"(?<=[.!?])\s+", p)):
            errors.append("the gate paragraph does not say the post options (the short version) come after the result")
    m = re.search(r"(?ms)^## Phase 2\b(.*?)(?=^## Phase 3\b)", skill)
    if not m:
        errors.append("SKILL.md has no '## Phase 2' section before '## Phase 3'")
    else:
        phase2 = m.group(1)
        heads = re.findall(r"(?m)^### Step (\d+), (.+)$", phase2)
        if any("hook" in t.lower() for _, t in heads):
            errors.append("SKILL.md Phase 2 still has a hook message step")
        result = [int(n) for n, t in heads if t.lower().startswith("the result")]
        short = [int(n) for n, t in heads if t.lower().startswith("the short version")]
        if len(result) != 1 or len(short) != 1:
            errors.append(f"SKILL.md Phase 2: expected one 'the result' step and one 'the short version' step, "
                          f"found {len(result)} and {len(short)}")
        elif result[0] >= short[0]:
            errors.append(f"SKILL.md Phase 2: the short version (Step {short[0]}) does not come after the result "
                          f"(Step {result[0]})")
        else:
            sm = re.search(r"(?ms)^### Step \d+, the short version.*?\n(.*?)(?=^### |\Z)", phase2)
            if not sm or "after the result" not in " ".join(sm.group(1).split()).lower():
                errors.append("SKILL.md's short version step does not say it comes after the result")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
