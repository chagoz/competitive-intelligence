"""C1: the shared page style uses only the text sizes named in the design
system.

- The named sizes are read from the PR's docs/design-system.md (harness.py,
  named_sizes): px values in the Size column of the section 2 roles table,
  plus px values in text-size exception clauses. Never a fixed list.
- Every .css file in templates/page-kit/ except sheet.css is read (kit.css is
  required). Every font-size, and the size in every font shorthand, must be a
  named px size; a var() is followed to its definition in those files.
  inherit/initial/unset/revert and 100%/1em are allowed; em, rem, %, pt,
  keywords and calc() of anything but named px fail.
- A failure for an unnamed size also prints every exception clause that did
  not count (and why) and says exactly where and how a size is named.
- At least one font size must be read, so an emptied style does not pass.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    problems, found = h.scan(root)
    if not found:
        problems.append("the shared page style sets no font size at all")
    out, seen = [], set()
    for p in problems:
        if p not in seen:
            seen.add(p)
            out.append(p)
    if any("is not a size the design system names" in p for p in out):
        _, _, ignored = h.named_sizes(root)
        out += ignored
        out.append("How to name a size: " + h.HOW_TO_NAME)
    return out


if __name__ == "__main__":
    h.main(run)
