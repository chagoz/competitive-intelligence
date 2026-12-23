"""C11 (S11): analysis-rules.md no longer prescribes a different line for a
quiet direct competitor than language-guidelines and the digest template:
"quiet" is dropped from the analysis-rules visibility line.

Reads <pr_root>/rules/analysis-rules.md, the paragraph starting
"**Visibility line" (case-insensitive):
- it exists and still offers the active wording ("active");
- it offers no "quiet" choice: no "quiet" inside a [ ... ] choice, and no
  "was quiet".
Reads <pr_root>/rules/language-guidelines.md: the quiet competitor format is
still there, as a line that starts with a bold label holding the words
"quiet" and "competitor" (case-insensitive), with a colon inside or just
after the bold. "**Quiet competitor:**" and the later
"**Quiet or unconfirmed competitor:**" (2.14.0, digest-store-format) both
count.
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
        print("usage: test_C11.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        ar = read(root, "rules/analysis-rules.md")
        lg = read(root, "rules/language-guidelines.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", ar) if p.lstrip().lower().startswith("**visibility line")]
    if len(paras) != 1:
        errors.append(f"expected one '**Visibility line' paragraph in analysis-rules.md, found {len(paras)}")
    else:
        p = paras[0].lower()
        if "active" not in p:
            errors.append("the visibility line no longer offers the active wording")
        if re.search(r"\[[^\]]*\bquiet\b[^\]]*\]", p) or "was quiet" in p:
            errors.append(f"the visibility line still offers a 'quiet' choice: '{paras[0][:140]}'")
    has_quiet_format = False
    for m in re.finditer(r"^\s*\*\*([^*\n]+)\*\*(:?)", lg, re.M):
        label, colon_after = m.group(1), m.group(2)
        if not (label.rstrip().endswith(":") or colon_after):
            continue
        if re.search(r"\bquiet\b", label, re.I) and re.search(r"\bcompetitors?\b", label, re.I):
            has_quiet_format = True
            break
    if not has_quiet_format:
        errors.append("language-guidelines.md lost its quiet competitor format")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
