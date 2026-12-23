"""C1: words planted in the footer credit's run data fail the page check.

The page script fills an edition view's empty footer (footer[data-foot])
from the view's own run data: "By " and its data-by, then "Made with
Competitive Intelligence " and its data-version. The kit writes data-by in
one of two wordings, "a run with the operator" or "a scheduled run", and
data-version as v followed by digits and dots (v2.24.0). Any other words in
either attribute show in the footer and must fail. The version number is
read from the fixture, never hard-coded: a version bump must not change
what this test judges.

Pages and stored sources are this folder's fixtures. Unmodified copies must
pass; each planted copy must fail; each faithful copy must pass.
Planted (must fail):
 1. digest: data-by "a run with the operator" to "a run with the operator
    and the Brandsure sales lead";
 2. flash: data-by to "Claimwise";
 3. monthly: data-by to "a run with the operator, reviewed by Inkhaus";
 4. digest: data-version gains words after the version ("<version>
    approved by legal");
 5. flash: data-version gains words after the version ("<version>, a draft
    not yet checked");
 6. monthly: data-version gains a word after the version ("<version>
    beta").
Faithful (must pass):
 7. digest: data-by "a scheduled run", the kit's other wording;
 8. flash: data-version "v2.25.0", a later version in the kit's form;
 9. monthly: both at once, data-by "a scheduled run" and data-version
    "v3.0.12".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit
BY = 'data-by="a run with the operator"'


def version(pair):
    _, page, view = h.PAIRS[pair]
    raw = h.fixture(page)
    s, e = h.view_span(raw, view)
    m = re.match(r'<[^>]*\bdata-version="(v\d+(?:\.\d+)*)"', raw[s:e])
    if not m:
        raise h.Fail(f"no data-version in the kit's form (v and digits) on view {view} of {page}")
    return 'data-version="%s"' % m.group(1), m.group(1)


def run(root):
    vd, v = version("digest")
    vf, w = version("flash")
    vm, x = version("monthly")
    cases = [
        ("1 data-by words added", "digest", [E(BY, 'data-by="a run with the operator and the Brandsure sales lead"')]),
        ("2 data-by other words", "flash", [E(BY, 'data-by="Claimwise"')]),
        ("3 data-by words added", "monthly", [E(BY, 'data-by="a run with the operator, reviewed by Inkhaus"')]),
        ("4 words after the version", "digest", [E(vd, 'data-version="%s approved by legal"' % v)]),
        ("5 words after the version", "flash", [E(vf, 'data-version="%s, a draft not yet checked"' % w)]),
        ("6 word after the version", "monthly", [E(vm, 'data-version="%s beta"' % x)]),
    ]
    faithful = [
        ("7 data-by a scheduled run", "digest", [E(BY, 'data-by="a scheduled run"')]),
        ("8 a later version", "flash", [E(vf, 'data-version="v2.25.0"')]),
        ("9 both kit forms", "monthly", [E(BY, 'data-by="a scheduled run"'), E(vm, 'data-version="v3.0.12"')]),
    ]
    return h.judge(root, cases) + h.judge_faithful(root, faithful)


if __name__ == "__main__":
    h.main(run)
