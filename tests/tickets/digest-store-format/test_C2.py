"""C2: the opening subtitle of a weekly digest carries no emoji.

- templates/digest-template-structure.md says so: at least one line or table
  row names the opening subtitle together with emoji and a negation (no,
  not, never, without), and no line that names the opening subtitle puts an
  emoji or "emoji" in it without a negation (so "contextual emoji matching
  the week's theme" or "Seasonal editions add a tree to the opening
  subtitle" fail).
- docs/examples/groundline-weekly-digest.md: the opening subtitle, the first
  line under the "# Competitive Intelligence Digest" title that is not blank
  and not a divider, holds no emoji.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    errors = []
    tpl = h.read(root, h.TEMPLATE)
    said = False
    for i, line in enumerate(tpl.splitlines(), 1):
        if not re.search(r"opening (subtitle|line)", line, re.I):
            continue
        emoji = h.has_emoji(line) or re.search(r"emoji", line, re.I)
        if not emoji:
            continue
        if h.NEG.search(line):
            if re.search(r"emoji", line, re.I):
                said = True
        else:
            errors.append(f"{h.TEMPLATE}:{i}: puts an emoji in the opening subtitle: {line.strip()[:90]}")
    if not said:
        errors.append(f"{h.TEMPLATE} does not say the opening subtitle carries no emoji")
    ex = h.example(root)
    sub = h.opening_subtitle(ex)
    if h.has_emoji(sub):
        errors.append(f"{h.EXAMPLE}: the opening subtitle carries an emoji: {sub.strip()[:90]}")
    return errors


if __name__ == "__main__":
    h.main(run)
