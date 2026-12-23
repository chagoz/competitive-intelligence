"""C1: the weekly digest's health line never names an identity look-back
that did not run, and names one that ran but could not read.

Reads <pr_root>/skills/weekly-digest/SKILL.md:
- the bullet starting "- **The health line**" (up to the next bullet, blank
  line or heading) must not contain, case-insensitive: "look-back not run",
  "look-back that did not run", "look-back did not run",
  "look-back was not run", "no identity look-back";
- the same bullet has a sentence naming both "look-back" and
  "could not read";
- the same bullet still names setup inputs missing, groups not read,
  sources not read;
- the paragraph starting "**The pick list is shown only after a complete
  search.**" still names "identity look-back" and "due".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

BANNED = ["look-back not run", "look-back that did not run",
          "look-back did not run", "look-back was not run",
          "no identity look-back"]
KEPT = ["setup inputs missing", "groups not read", "sources not read"]
COMPLETE = "**The pick list is shown only after a complete search.**"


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
    errors = []
    starts = [i for i, l in enumerate(lines) if l.startswith("- **The health line**")]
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
                errors.append(f"health line rule still names a look-back that did not run: '{b}'")
        sentences = re.split(r"(?<=[.:;])\s+", rule)
        if not any("look-back" in s and "could not read" in s for s in sentences):
            errors.append("health line rule does not name a look-back that could not read "
                          "(e.g. 'the identity look-back could not read [company]')")
        for k in KEPT:
            if k not in rule:
                errors.append(f"health line rule no longer names: '{k}'")
    paras = [p for p in re.split(r"\n\s*\n", text) if p.lstrip().startswith(COMPLETE)]
    if len(paras) != 1:
        errors.append(f"expected one paragraph starting '{COMPLETE}', found {len(paras)}")
    else:
        p = " ".join(paras[0].split()).lower()
        if "identity look-back" not in p or "due" not in p:
            errors.append("Step 5.1 no longer counts the identity look-back, when it is due, in a complete search")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
