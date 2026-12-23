"""C3: Step 6 opens by saying scoring waits for the Step 5.1 Scan check.

Reads <pr_root>/skills/weekly-digest/SKILL.md and digest_check.py:
- the section from the heading "### Step 6, score" to the next heading has,
  as its first sentence (bold and code marks ignored, before any other
  text of the section), one holding "only after", "5.1", "scan check",
  "pass" and "run record" (case aside);
- that sentence comes before the scoring instruction "Score every surviving
  finding" (when the section still holds it);
- the ```python block under "## Check script" equals digest_check.py line by
  line (trailing whitespace and trailing blank lines ignored).
Exit 0 pass, 1 fail.
"""
import difflib
import os
import re
import sys


def section(text, start):
    lines = text.splitlines()
    i = next((k for k, l in enumerate(lines) if re.match(start, l)), None)
    if i is None:
        return None
    out = []
    for l in lines[i + 1:]:
        if re.match(r"^#{1,6} ", l):
            break
        out.append(l)
    return "\n".join(out)


def norm(s):
    lines = [l.rstrip() for l in s.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def main():
    if len(sys.argv) != 2:
        print("usage: test_C3.py <pr_root>")
        return 1
    d = os.path.join(os.path.abspath(sys.argv[1]), "skills", "weekly-digest")
    try:
        skill = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
        script = open(os.path.join(d, "digest_check.py"), encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL\n- cannot read the weekly digest skill: {e}")
        return 1
    errors = []
    s6 = section(skill, r"^### Step 6, score\b")
    if s6 is None:
        errors.append("SKILL.md has no '### Step 6, score' heading")
    else:
        body = re.sub(r"\*\*|`", "", s6).strip()
        first = re.split(r"(?<=[.!?])\s+(?=[A-Z\[(\"])|\n\s*\n", body, maxsplit=1)[0] if body else ""
        words = ("only after", "5.1", "scan check", "pass", "run record")
        missing = [w for w in words if w not in first.lower()]
        if missing:
            errors.append(f"Step 6 does not open with a sentence saying scoring starts only after the Step 5.1 Scan check "
                          f"has passed and its line is in the run record (missing {missing}); its first sentence is: {first[:200]!r}")
        k = body.find("Score every surviving finding")
        if k != -1 and k < len(first):
            errors.append("Step 6 gives its scoring instruction before saying scoring waits for the Scan check")
    m = re.search(r"(?ms)^## Check script\s*\n.*?^```python[ \t]*\n(.*?)^```[ \t]*$", skill)
    if not m:
        errors.append("SKILL.md has no ```python block under '## Check script'")
    else:
        a, b = norm(m.group(1)), norm(script)
        if a != b:
            diff = list(difflib.unified_diff(a, b, "SKILL.md copy", "digest_check.py", n=0, lineterm=""))
            errors.append("the script embedded in SKILL.md differs from digest_check.py:\n" + "\n".join(diff[:20]))
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
