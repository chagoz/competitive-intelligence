"""C1: the weekly digest's health line no longer names a stopped research
pass as a reason, and the resume rule of Step 5.1 stays.

Reads <pr_root>/skills/weekly-digest/SKILL.md:
- the bullet starting "- **The health line**" (up to the next bullet, blank
  line or heading) must not contain, case-insensitive: "stopped early",
  "stopped before", "pass that stopped", "search that stopped",
  "incomplete search", "stopped search";
- the same bullet still names the other reasons: setup inputs missing,
  groups not read, sources not read, the identity look-back;
- the file still has "When the search stops before it is complete" and
  "the run shows no pick list".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

BANNED = ["stopped early", "stopped before", "pass that stopped",
          "search that stopped", "incomplete search", "stopped search"]
KEPT = ["setup inputs missing", "groups not read", "sources not read",
        "identity look-back"]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C1.py <pr_root>")
        return 1
    path = os.path.join(sys.argv[1], "skills", "weekly-digest", "SKILL.md")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1
    lines = text.splitlines()
    starts = [i for i, l in enumerate(lines) if l.startswith("- **The health line**")]
    errors = []
    if len(starts) != 1:
        errors.append(f"expected one '- **The health line**' bullet, found {len(starts)}")
    else:
        i = starts[0]
        bullet = [lines[i]]
        for l in lines[i + 1:]:
            if not l.strip() or l.lstrip().startswith("- ") or l.startswith("#"):
                break
            bullet.append(l)
        rule = " ".join(" ".join(bullet).split()).lower()
        for b in BANNED:
            if b in rule:
                errors.append(f"health line rule still names a stopped pass: '{b}'")
        for k in KEPT:
            if k not in rule:
                errors.append(f"health line rule no longer names: '{k}'")
    flat = " ".join(text.split())
    if "When the search stops before it is complete" not in flat:
        errors.append("Step 5.1 resume rule missing: 'When the search stops before it is complete'")
    if "the run shows no pick list" not in flat:
        errors.append("Step 5.1 resume rule missing: 'the run shows no pick list'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
