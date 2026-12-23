"""C1: a change to any tooltip's words fails the page check.

A tooltip is the element of class pop (inside a .tip) whose words show on
hover or focus. Pages and stored sources are this folder's fixtures (copies
of the example pages, invented Groundline data). For each pair the
unmodified copy must pass parity; each planted copy must fail.

Planted, one tooltip's words changed and nothing else:
 digest, view week-2026-11-30:
  1. a source date tooltip "Dated 24 Nov 2026." to "Dated 14 Nov 2026."
     (stored: Inkhaus press release, 24 November 2026)
  2. "Dated 26 and 27 Nov 2026." to "Dated 26 and 28 Nov 2026."
  3. the certainty tooltip "Confirmed: we are confident this is accurate,
     whoever said it." to "Confirmed: a reseller told us, whoever said it."
  4. a sentence added in a tooltip: "Dated 25 Nov 2026." to "Dated 25 Nov
     2026. Embargoed until the launch event."
 flash, its edition view:
  5. "Dated 18 Nov 2026." to "Dated 8 Nov 2026."
  6. the first "Reported: credible, but not fully verified yet." to
     "Reported: fully verified by two buyers."
  7. "Seen 3 Dec 2026." to "Seen 2 Dec 2026."
 monthly, view month-2026-11:
  8. "Seen 19 Nov 2026." to "Seen 9 Nov 2026."
  9. "Inferred: our own reading, not stated by a source." to "Inferred:
     stated by the company itself."
 10. the Stories that built tooltip name Brandsure changed to Sorrel.
 profile, view inkhaus:
 11. "Dated 24 Nov 2026" to "Dated 23 Nov 2026" (stored Dated: 2026-11-24)
 12. the Our reading tooltip "What we conclude from the evidence, not what
     they say." to "What they say, not what we conclude."
 13. the first certainty tooltip "Confirmed: we are confident ..." to
     "Confirmed: the company says so, whoever said it."
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit
POP = '<span class="pop">'
CONF = POP + "Confirmed: we are confident this is accurate, whoever said it.</span>"
REP = POP + "Reported: credible, but not fully verified yet.</span>"

CASES = [
    ("1 source date", "digest", [E(POP + "Dated 24 Nov 2026.</span>", POP + "Dated 14 Nov 2026.</span>")]),
    ("2 two dates", "digest", [E(POP + "Dated 26 and 27 Nov 2026.</span>", POP + "Dated 26 and 28 Nov 2026.</span>")]),
    ("3 certainty words", "digest", [E(CONF, POP + "Confirmed: a reseller told us, whoever said it.</span>")]),
    ("4 sentence added", "digest", [E(POP + "Dated 25 Nov 2026.</span>",
                                      POP + "Dated 25 Nov 2026. Embargoed until the launch event.</span>")]),
    ("5 source date", "flash", [E(POP + "Dated 18 Nov 2026.</span>", POP + "Dated 8 Nov 2026.</span>")]),
    ("6 certainty words", "flash", [E(REP, POP + "Reported: fully verified by two buyers.</span>")]),
    ("7 seen date", "flash", [E(POP + "Seen 3 Dec 2026.</span>", POP + "Seen 2 Dec 2026.</span>")]),
    ("8 seen date", "monthly", [E(POP + "Seen 19 Nov 2026.</span>", POP + "Seen 9 Nov 2026.</span>")]),
    ("9 certainty words", "monthly", [E(POP + "Inferred: our own reading, not stated by a source.</span>",
                                        POP + "Inferred: stated by the company itself.</span>")]),
    ("10 story tooltip name", "monthly", [E('<span class="li2"><b>Brandsure</b></span>',
                                            '<span class="li2"><b>Sorrel</b></span>')]),
    ("11 source date", "inkhaus", [E(POP + "Dated 24 Nov 2026</span>", POP + "Dated 23 Nov 2026</span>")]),
    ("12 our reading words", "inkhaus", [E(POP + "What we conclude from the evidence, not what they say.</span>",
                                           POP + "What they say, not what we conclude.</span>")]),
    ("13 certainty words", "inkhaus", [E(CONF, POP + "Confirmed: the company says so, whoever said it.</span>")]),
]


def run(root):
    return h.judge(root, CASES)


if __name__ == "__main__":
    h.main(run)
