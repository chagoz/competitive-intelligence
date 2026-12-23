"""C5 (S05): the Slack bullet formula in language-guidelines Part 2 no
longer asks for a "what it means for us" half.

Reads <pr_root>/rules/language-guidelines.md, Part 2 (from "## PART 2" to
"## PART 3"):
- no line that mentions a bullet holds "for us" (case-insensitive);
- the "### Slack bullet formula" section, when it is still there, names the
  market or the buyers, or points to slack-message-template.md.
Part 1 ("### The Slack message rule") and slack-message-template.md keep
"never about us".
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
        print("usage: test_C5.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        lg = read(root, "rules/language-guidelines.md")
        sl = read(root, "templates/slack-message-template.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    m = re.search(r"(?ms)^## PART 2\b.*?(?=^## PART 3\b|\Z)", lg)
    if not m:
        print("FAIL\n- no '## PART 2' in rules/language-guidelines.md")
        return 1
    part2 = m.group(0)
    for line in part2.splitlines():
        low = line.lower()
        if "bullet" in low and "for us" in low:
            errors.append(f"Part 2 still asks a bullet for a 'for us' half: '{line.strip()[:120]}'")
    s = re.search(r"(?ms)^### Slack bullet formula\s*\n(.*?)(?=^#{2,3} |\Z)", part2)
    if s:
        body = " ".join(s.group(1).split()).lower()
        if "for us" in body or "second part" in body:
            errors.append("the Slack bullet formula still has a second, about-us half")
        if not re.search(r"market|buyer|slack-message-template", body):
            errors.append("the Slack bullet formula names neither the market, the buyers nor slack-message-template.md")
    p1 = re.search(r"(?ms)^### The Slack message rule\s*\n(.*?)(?=^#{2,3} |\Z)", lg)
    if not p1 or "never about us" not in " ".join(p1.group(1).split()).lower():
        errors.append("Part 1's Slack message rule lost 'never about us'")
    if "never about us" not in " ".join(sl.split()).lower():
        errors.append("slack-message-template.md lost 'never about us'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
