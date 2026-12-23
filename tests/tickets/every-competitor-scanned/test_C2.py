"""C2: the weekly digest skill asks for one Scan line per listed competitor.

Reads <pr_root>/skills/weekly-digest/SKILL.md and digest_check.py:
- Step 4 (from "### Step 4" to the next heading) mentions "Scan:" and has a
  sentence holding "one", "line" and "listed competitor" (case aside);
- Step 5.1 (from "### Step 5.1" to the next heading) has a sentence holding
  "complete", "every listed competitor" and "Scan" (case aside);
- "--list" appears in SKILL.md and in a line starting "Command, sheet";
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
    out = [lines[i]]
    for l in lines[i + 1:]:
        if re.match(r"^#{1,6} ", l):
            break
        out.append(l)
    return "\n".join(out)


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+|\n\s*\n", text) if s.strip()]


def norm(s):
    lines = [l.rstrip() for l in s.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2.py <pr_root>")
        return 1
    d = os.path.join(os.path.abspath(sys.argv[1]), "skills", "weekly-digest")
    try:
        skill = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
        script = open(os.path.join(d, "digest_check.py"), encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL\n- cannot read the weekly digest skill: {e}")
        return 1
    errors = []
    s4 = section(skill, r"^### Step 4\b")
    if s4 is None:
        errors.append("SKILL.md has no '### Step 4' heading")
    else:
        if "Scan:" not in s4:
            errors.append("Step 4 does not mention the 'Scan:' line")
        if not any(all(w in x.lower() for w in ("one", "line", "listed competitor")) for x in sentences(s4)):
            errors.append("Step 4 has no sentence saying one line per listed competitor")
    s51 = section(skill, r"^### Step 5\.1\b")
    if s51 is None:
        errors.append("SKILL.md has no '### Step 5.1' heading")
    elif not any(all(w in x.lower() for w in ("complete", "every listed competitor", "scan")) for x in sentences(s51)):
        errors.append("Step 5.1 has no sentence saying the search is complete only when every listed competitor has its Scan line")
    if "--list" not in skill:
        errors.append("SKILL.md never mentions --list")
    if not any(l.lstrip().startswith("Command, sheet") and "--list" in l for l in skill.splitlines()):
        errors.append("the 'Command, sheet' line does not run the sheet check with --list")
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
