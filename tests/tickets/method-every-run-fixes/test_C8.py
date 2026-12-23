"""C8 (S08): language-guidelines Part 1's item rule (title, body, Read date)
is scoped to profile items, not digest signals.

Reads <pr_root>/rules/language-guidelines.md, Part 1 (from "## PART 1" to
"## PART 2"), every paragraph that states the item rule: one that holds
"title and a body", "one date per item" or "Read [date]"
(case-insensitive). At least one such paragraph exists, and each:
- names "profile";
- names a digest signal only to scope it out: any sentence that holds
  "digest" also holds "not", "never", "except", "Part 2", "digest template"
  or "own".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

KEYS = ["title and a body", "one date per item", "read [date]"]
SCOPE = ["not", "never", "except", "part 2", "digest template", "digest-template", "own"]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C8.py <pr_root>")
        return 1
    path = os.path.join(sys.argv[1], "rules", "language-guidelines.md")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1
    m = re.search(r"(?ms)^## PART 1\b.*?(?=^## PART 2\b|\Z)", text)
    if not m:
        print("FAIL\n- no '## PART 1' in rules/language-guidelines.md")
        return 1
    errors = []
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", m.group(0))]
    rule = [p for p in paras if any(k in p.lower() for k in KEYS)]
    if not rule:
        errors.append("Part 1 no longer states the item rule (title and body, Read date)")
    for p in rule:
        low = p.lower()
        if "profile" not in low:
            errors.append(f"Part 1 item rule is not scoped to profile items: '{p[:120]}'")
        for s in re.split(r"(?<=[.!?])\s+|\(|\)", low):
            if "digest" in s and not any(re.search(r"\b" + re.escape(w) + r"\b", s) for w in SCOPE):
                errors.append(f"Part 1 item rule still covers digest signals: '{s.strip()[:120]}'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
