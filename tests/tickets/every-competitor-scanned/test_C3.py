"""C3: an item listed without a date is opened to read its own date.

Reads <pr_root>/skills/weekly-digest/SKILL.md. Step 5, the recency gate
(from the line starting "### Step 5," to the next heading), has a sentence
holding "without a date" (case aside), "open" and "own date": an item a list
or index page shows without a date is opened to read its own date before it
is kept or dropped.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: test_C3.py <pr_root>")
        return 1
    path = os.path.join(os.path.abspath(sys.argv[1]), "skills", "weekly-digest", "SKILL.md")
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError as e:
        print(f"FAIL\n- cannot read SKILL.md: {e}")
        return 1
    i = next((k for k, l in enumerate(lines) if l.startswith("### Step 5,")), None)
    if i is None:
        print("FAIL\n- SKILL.md has no '### Step 5,' heading")
        return 1
    body = []
    for l in lines[i + 1:]:
        if re.match(r"^#{1,6} ", l):
            break
        body.append(l)
    text = "\n".join(body)
    sents = [s.lower() for s in re.split(r"(?<=[.!?])\s+|\n\s*\n", text) if s.strip()]
    if not any("without a date" in s and "open" in s and "own date" in s for s in sents):
        print("FAIL\n- Step 5 has no sentence saying an item listed without a date on a list or index page "
              "is opened to read its own date (holding 'without a date', 'open' and 'own date')")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
