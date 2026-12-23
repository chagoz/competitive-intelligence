"""C2: the example weekly page passes the page check that reads each grouped
name's own profile link.

Run from <pr_root> as `python3 -I -B skills/weekly-digest/digest_check.py
parity docs/examples/groundline-weekly-digest.md --rendered <page copy>
--view <weekly view key>`. Page copies go to a temp folder outside
<pr_root>.
A pass on the unmodified example alone already holds before the build, so
it could not fail first as docs/checks.md asks of a new test. The test
pairs it with a control showing the pass is earned by reading the links:
the same example with every name of its grouped row drawn as plain text
(no link at all), a plant C1 does not use. Both together are "the example
passes the check that reads the links".
Asserts:
 1. Parity passes on an unmodified copy of the example page.
 2. Parity fails on the copy whose grouped row draws its names with no
    link.
Exit 0 pass, 1 fail.
"""
import html as htmlmod
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    raw = h.read(root, h.WEEKLY_PAGE)
    key, _ = h.weekly_view(raw)
    at, cell, ls = h.grouped_cell(raw)
    new = cell
    for l in reversed(ls):
        new = new[:l["span"][0]] + htmlmod.escape(l["name"], quote=False) + new[l["span"][1]:]
    with h.Scratch() as s:
        ok, out = h.parity(root, s.write("example.html", raw), key)
        if not ok:
            return [f"parity fails on the unmodified {h.WEEKLY_PAGE} --view {key}; it must pass:\n" + h.short(out)]
        ok, out = h.parity(root, s.write("unlinked.html", h.with_cell(raw, at, cell, new)), key)
        if ok:
            return [f"parity passes the example with its grouped row's names ({', '.join(l['name'] for l in ls)}) "
                    f"drawn with no profile link (--view {key}); the example's pass does not read the profile links"]
    return []


if __name__ == "__main__":
    h.main(run)
