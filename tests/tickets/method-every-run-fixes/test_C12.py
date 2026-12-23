"""C12 (S15): who published an edition, shown in its footer and stamp line
(`data-by`), follows how the research pass started: "a scheduled run" when a
schedule started the research pass, "a run with the operator" otherwise.

Reads <pr_root>/templates/read-layer-adapters.md and
<pr_root>/templates/digest-template-structure.md. A defining sentence is one
that names "a scheduled run" (or "by a scheduled run") together with
"when", "started", "otherwise" or "if":
- read-layer-adapters.md has at least one defining sentence;
- every defining sentence in either file names the research pass
  ("research").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

FILES = ["templates/read-layer-adapters.md", "templates/digest-template-structure.md"]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C12.py <pr_root>")
        return 1
    errors = []
    found = {}
    for rel in FILES:
        path = os.path.join(sys.argv[1], rel)
        try:
            text = open(path, encoding="utf-8").read()
        except OSError as e:
            print(f"FAIL: cannot read {path}: {e}")
            return 1
        flat = " ".join(text.split())
        defs = [s for s in re.split(r"(?<=[.!?])\s+", flat)
                if "scheduled run" in s.lower() and re.search(r"\b(when|started|starts|otherwise|if)\b", s, re.I)]
        found[rel] = defs
        for s in defs:
            if "research" not in s.lower():
                errors.append(f"{rel}: who published does not say it follows how the research pass started: '{s[:160]}'")
    if not found[FILES[0]]:
        errors.append(f"{FILES[0]} no longer says when who published reads \"a scheduled run\"")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
