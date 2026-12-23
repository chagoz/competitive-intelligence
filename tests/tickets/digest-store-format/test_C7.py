"""C7: each opportunity stores its kind on its own line before its title,
one of: Sales point, Content angle, Product signal.

- templates/digest-template-structure.md holds all three kinds, written
  exactly with their capital first letter.
- docs/examples/groundline-weekly-digest.md, section Opportunities: a kind
  line is a line whose stripped text is exactly one kind (a trailing colon
  allowed). Every item title (a ### heading, a line opening with bold, or a
  numbered list line, as in harness.item_titles; kind lines themselves are
  not titles) has a kind line as the nearest non-blank line above it. At
  least one opportunity, and as many kind lines as titles.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

KINDS = ["Sales point", "Content angle", "Product signal"]


def kind_of(line):
    s = h.strip(re.sub(r"^#{1,6}\s+", "", line.strip())).rstrip(":").strip()
    return s if s in KINDS else None


def run(root):
    errors = []
    tpl = h.read(root, h.TEMPLATE)
    for k in KINDS:
        if k not in tpl:
            errors.append(f"{h.TEMPLATE} does not name the opportunity kind '{k}'")
    ex = h.example(root)
    lines = h.section(ex, "opportunities")
    kinds = [l for l in lines if kind_of(l)]
    titles = [(raw, t) for raw, t in h.item_titles(lines) if not kind_of(raw)]
    if not titles:
        errors.append(f"{h.EXAMPLE}: Opportunities shows no opportunity title")
    for raw, _ in titles:
        i = lines.index(raw)
        prev = next((l for l in reversed(lines[:i]) if l.strip()), "")
        if not kind_of(prev):
            errors.append(f"{h.EXAMPLE}: opportunity has no kind line (Sales point, Content angle or Product signal) "
                          f"right above its title: {raw.strip()[:80]}")
    if titles and len(kinds) != len(titles):
        errors.append(f"{h.EXAMPLE}: Opportunities has {len(titles)} titles but {len(kinds)} kind lines")
    return errors


if __name__ == "__main__":
    h.main(run)
