"""C4: a changed Read date fails the page check.

A Read date is the "Read <date>" part of an item's source line (.src), the
date the run read the source. On a profile each point stores it as
"- Read: YYYY-MM-DD" and the page must show that point's stored date. A
weekly, flash or monthly edition stores no Read part: its sources are read
on the run's date, so every Read date on an edition view must be the
edition's run date, the date the view carries as data-published (and its
date line shows). A Read date naming another day fails.

Pages and stored sources are this folder's fixtures. Unmodified copies must
pass; each planted copy must fail.
Planted (one Read date changed, nothing else):
 digest week-2026-11-30 (published 2026-11-30): 1. the first "Read 30 Nov"
  to "Read 2 Dec"; 2. the fourth (the Sorrel pulse bullet) to "Read 29 Nov".
 flash (published 2026-12-09): 3. the first "Read 9 Dec" to "Read 10 Dec".
 monthly month-2026-11 (published 2026-12-01): 4. the first "Read 1 Dec" to
  "Read 30 Nov".
 profile inkhaus: 5. "Read 30 Nov 2026" (stored Read: 2026-11-30) to "Read
  29 Nov 2026".
 profile sorrel: 6. "Read 30 Nov 2026" (stored Read: 2026-11-30) to "Read
  20 Nov 2026", a date the profile stores for another point.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit

CASES = [
    ("1 first Read date", "digest", [E("<span>Read 30 Nov</span>", "<span>Read 2 Dec</span>")]),
    ("2 pulse Read date", "digest", [E("<span>Read 30 Nov</span>", "<span>Read 29 Nov</span>", 3)]),
    ("3 first Read date", "flash", [E("<span>Read 9 Dec</span>", "<span>Read 10 Dec</span>")]),
    ("4 first Read date", "monthly", [E("<span>Read 1 Dec</span>", "<span>Read 30 Nov</span>")]),
    ("5 point Read date", "inkhaus", [E("<span>Read 30 Nov 2026</span>", "<span>Read 29 Nov 2026</span>")]),
    ("6 point Read date", "sorrel", [E("<span>Read 30 Nov 2026</span>", "<span>Read 20 Nov 2026</span>")]),
]


def run(root):
    return h.judge(root, CASES)


if __name__ == "__main__":
    h.main(run)
