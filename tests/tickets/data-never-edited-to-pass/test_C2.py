"""C2: the check still fails a page that changes, drops or adds words in
such a line.

Run from <pr_root> as `python3 -I -B skills/weekly-digest/digest_check.py
parity fixtures/profile-brandsure.md --rendered <page copy> --view
brandsure`. Page copies go to a temp folder outside <pr_root>; only the
drawn source line is changed, never the stored profile.
Failing that page alone already holds before the build (the check fails
the faithful page too), so, as parity-grouped-links test_C2 does, the test
first asserts the faithful page passes: a failure of each plant must come
from the plant, not from the line's form.
Asserts:
 1. Parity passes on the faithful page.
 2. Parity fails on each copy of it whose drawn source line:
    a. changes a word ("bounded absence" drawn "partial absence");
    b. drops a word ("bounded" left out);
    c. adds a word ("checked twice September 9, 2026");
    d. changes a chip's word (the second "✅ Confirmed" drawn
       "✅ Reported", so the marks still match).
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def cases(page):
    a, b = h.drawn_line(page)
    line = page[a:b]
    i = line.rfind("✅ Confirmed")
    return [
        ("a word changed (bounded drawn partial)", h.replace_in_line(page, "bounded absence", "partial absence")),
        ("a word dropped (bounded)", h.replace_in_line(page, "as bounded absence", "as absence")),
        ("a word added (checked twice)", h.replace_in_line(page, "checked September", "checked twice September")),
        ("a chip's word changed (the second Confirmed drawn Reported)",
         page[:a] + line[:i] + "✅ Reported" + line[i + len("✅ Confirmed"):] + page[b:]),
    ]


def run(root):
    page = h.read_file(h.PAGE)
    h.source_line(h.read_file(h.PROFILE))
    errors = []
    with h.Scratch() as s:
        ok, out = h.parity(root, h.PROFILE, h.PAGE)
        if not ok:
            errors.append(f"parity fails on the faithful page (--view {h.VIEW}); it must pass, so that each "
                          "plant below fails for its own change:\n" + h.short(out))
        for i, (what, new) in enumerate(cases(page), 1):
            if new == page:
                errors.append(f"plant {i} ({what}) did not change the page")
                continue
            ok, out = h.parity(root, h.PROFILE, s.write(f"plant-{i}.html", new))
            if ok:
                errors.append(f"plant {i}: parity passes a page whose source line has {what}; it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
