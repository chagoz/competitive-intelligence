"""C7 (S07): templates/digest-template-structure.md has a legend element
after the opening subtitle.

Reads <pr_root>/templates/digest-template-structure.md:
- in the section "## Section order, with headers" (up to the next "## "
  heading), "legend" (case-insensitive) comes after "Opening subtitle" and
  before "Three things to remember"; or
- anywhere in the file, a sentence places a legend right after the opening
  subtitle ("legend" with "after", "under" or "below" and "opening
  subtitle").
The section order still runs Opening subtitle, then Three things to
remember.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: test_C7.py <pr_root>")
        return 1
    path = os.path.join(sys.argv[1], "templates", "digest-template-structure.md")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1
    errors = []
    m = re.search(r"(?ms)^## Section order, with headers\s*\n(.*?)(?=^## |\Z)", text)
    if not m:
        print("FAIL\n- no '## Section order, with headers' section")
        return 1
    sec = m.group(1).lower()
    sub = sec.find("opening subtitle")
    three = sec.find("three things to remember")
    if sub < 0 or three < 0 or sub > three:
        errors.append("section order no longer runs Opening subtitle, then Three things to remember")
    in_table = sub >= 0 and three >= 0 and "legend" in sec[sub:three]
    flat = " ".join(text.split()).lower()
    in_prose = any("legend" in s and "opening subtitle" in s and re.search(r"\b(after|under|below)\b", s)
                   for s in re.split(r"(?<=[.!?])\s+", flat))
    if not (in_table or in_prose):
        errors.append("the digest structure has no legend element after the opening subtitle")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
