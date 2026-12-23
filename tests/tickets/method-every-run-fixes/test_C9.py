"""C9 (S09): skills/weekly-digest/digest_check.py and the copy of its code
embedded in SKILL.md are identical: the whole script, every mode.

Reads <pr_root>/skills/weekly-digest/SKILL.md and takes the one ```python
block under the "## Check script" heading (up to the line that is only
```). Compares it with <pr_root>/skills/weekly-digest/digest_check.py line
by line, normalising only trailing whitespace on each line and blank lines
at the end of the file. Prints the first differing lines.
Exit 0 pass, 1 fail.
"""
import difflib
import os
import re
import sys


def norm(s):
    lines = [l.rstrip() for l in s.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def main():
    if len(sys.argv) != 2:
        print("usage: test_C9.py <pr_root>")
        return 1
    d = os.path.join(sys.argv[1], "skills", "weekly-digest")
    try:
        skill = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
        script = open(os.path.join(d, "digest_check.py"), encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    m = re.search(r"(?ms)^## Check script\s*\n.*?^```python[ \t]*\n(.*?)^```[ \t]*$", skill)
    if not m:
        print("FAIL\n- SKILL.md has no ```python block under '## Check script'")
        return 1
    a, b = norm(m.group(1)), norm(script)
    if a != b:
        diff = list(difflib.unified_diff(a, b, "SKILL.md copy", "digest_check.py", n=0, lineterm=""))
        print("FAIL\n- the script embedded in SKILL.md differs from digest_check.py:")
        print("\n".join(diff[:40]))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
