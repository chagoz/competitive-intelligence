"""C6: every gap line is stored in one form, opening with one of: Not
scanned, Stopped early, Could not be read, Not confirmed, Missing.

templates/digest-template-structure.md and rules/language-guidelines.md each
define the form: one paragraph (lines with no blank line between, so a whole
table or list counts as one) holds all five openings, written exactly with
their capital first letter, and the word "gap" is in that paragraph or in
the nearest heading above it. The five may be in
backticks, bold or quotes.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

OPENINGS = ["Not scanned", "Stopped early", "Could not be read", "Not confirmed", "Missing"]


def run(root):
    errors = []
    for rel in (h.TEMPLATE, h.GUIDELINES):
        t = h.read(root, rel)
        heading, best, ok = "", [], False
        for p in h.paragraphs(t):
            for l in p.splitlines():
                if re.match(r"^#{1,6}\s", l):
                    heading = l
            found = [o for o in OPENINGS if re.search(r"(?<![A-Za-z])" + re.escape(o) + r"\b", p)]
            if len(found) > len(best):
                best = found
            if len(found) == len(OPENINGS) and re.search(r"\bgaps?\b", p + "\n" + heading, re.I):
                ok = True
                break
        if not ok:
            missing = [o for o in OPENINGS if o not in best]
            errors.append(f"{rel} does not define the gap line form: no paragraph on gap lines holds all of "
                          + ", ".join(OPENINGS)
                          + (f" (the closest lacks: {', '.join(missing)})" if missing
                             else " (the paragraph holding them is not about gaps)"))
    return errors


if __name__ == "__main__":
    h.main(run)
