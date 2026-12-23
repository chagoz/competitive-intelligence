"""C5: the design system lives in docs/ and the README points to it.

- docs/design-system.md exists, has more than 100 lines, at least 6 markdown
  headings, and at least one heading naming components ("component",
  any case);
- README.md has a markdown link to docs/design-system.md (an anchor after it
  is fine).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    errors = []
    path = os.path.join(root, "docs", "design-system.md")
    if not os.path.isfile(path):
        errors.append("docs/design-system.md does not exist")
    else:
        lines = h.read(path).splitlines()
        heads = [l for l in lines if re.match(r"#{1,6}\s+\S", l)]
        if len(lines) <= 100:
            errors.append(f"docs/design-system.md has {len(lines)} lines, needs more than 100")
        if len(heads) < 6:
            errors.append(f"docs/design-system.md has {len(heads)} headings, needs at least 6")
        if not any("component" in l.lower() for l in heads):
            errors.append("docs/design-system.md has no heading naming components")
    readme = h.read(os.path.join(root, "README.md"))
    if not re.search(r"\]\(\s*(\./)?docs/design-system\.md(#[^)\s]*)?\s*\)", readme):
        errors.append("README.md has no link to docs/design-system.md")
    return errors


if __name__ == "__main__":
    h.main(run)
