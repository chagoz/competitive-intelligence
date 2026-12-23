"""C6 (every example page): the rules R1 to R4 hold on every example page
under docs/, by this test's own reading and by scripts/check-pages.py.

The pages: every .html file under docs/ (the example pages). The new flash
and monthly example pages (docs/examples/groundline-flash-page.html,
docs/examples/groundline-monthly-page.html) must be among them.
This test's own reading (harness.rule_faults), on each page's stored HTML:
 R1: the element just before a table (a section subtitle p.sub skipped;
     when the table opens its wrapper, the wrapper's previous element) is
     never a bold label (class lab).
 R2: every th, summary, eyebrow or label whose text starts with Story or
     Stories (header, rail, back link, footer, legend and tooltips left out)
     holds an svg use of #i-story.
 R3: in a table of class cmp, sty, cis2 or hub, or whose first column title
     is Competitor, Story or Company, the first cell of each body row holds
     an element of class cn; so does the first element of a watch list row
     (.wr).
 R4: in every meta line (.meta, outside tooltips) the parts run Talk or
     Implement, then the threat (a part starting with High, Moderate, Low),
     then anything else; in the page text, the H2 edition rows (.rk), the
     L7 threat summary (.risk), the rail key and tooltip headers (counts,
     not levels) left out, every level reads "<Level> threat <n>": no
     "High threat" without its number, no "High 4" or "High 4/5", no
     "Medium threat", and no cell, span or line holding only "High",
     "Moderate" or "Low".
Then `python3 -I -B scripts/check-pages.py <page>` exits 0 for each page,
and `python3 -I -B scripts/check-pages.py` with no argument exits 0, with
no line starting with FAIL.
On main this fails: the script is missing, the two pages are missing, the
digest page titles its Other competitors table with p.lab, the stories and
profiles pages title their Story column and Stories sections without the
icon, and a profile's Decided callouts write "High 4" and "Low 2 to High 5".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    errors = []
    pages = []
    for d, _, fs in os.walk(h.path(root, "docs")):
        for f in fs:
            if f.lower().endswith(".html"):
                pages.append(os.path.join(d, f))
    pages.sort()
    rels = [os.path.relpath(p, root).replace(os.sep, "/") for p in pages]
    for need in (h.FLASH_PAGE, h.MONTHLY_PAGE):
        if need not in rels:
            errors.append(f"{need} is missing; every example page must hold the rules")
    for p, r in zip(pages, rels):
        errors += h.rule_faults(h.read_abs(p), r)
    script = h.path(root, h.CHECK_PAGES)
    if not os.path.isfile(script):
        errors.append(f"{h.CHECK_PAGES} is missing")
        return errors
    for p, r in zip(pages, rels):
        code, out = h.check_pages(root, [p])
        if code != 0 or re.search(r"(?m)^FAIL", out or ""):
            errors.append(f"check-pages.py {r} exits {code}; it must exit 0:\n" + h.short(out, 300))
    code, out = h.check_pages(root, [])
    if code != 0 or re.search(r"(?m)^FAIL", out or ""):
        errors.append(f"check-pages.py with no argument exits {code}; it must exit 0:\n" + h.short(out, 300))
    return errors


if __name__ == "__main__":
    h.main(run)
