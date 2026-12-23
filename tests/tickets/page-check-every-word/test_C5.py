"""C5: every example page still passes the page check.

Reads <pr_root>'s example pages and stored sources (not the fixtures), so
it judges the pages as the build leaves them:
- docs/examples/groundline-digest-page.html, view week-2026-11-30, against
  docs/examples/groundline-weekly-digest.md;
- docs/examples/groundline-flash-page.html, its flash view, against
  docs/examples/groundline-flash-report.md;
- docs/examples/groundline-monthly-page.html, view month-2026-11, against
  docs/examples/groundline-monthly-review.md;
- docs/examples/groundline-profiles-page.html, every view other than the
  home (data-default), against docs/examples/groundline-profiles/<key>.md.
The stories page has no stored source, so parity does not apply to it.
Each must exit 0 with a PASS line.

Precondition (so this guard only counts once the stricter check is built,
as docs/checks.md asks of a new ticket's tests): two of the planted pages
of C1 and C3 must fail parity on the fixtures: the digest certainty
tooltip's words changed (C1 case 3) and lead pick 3's body hidden with the
hidden attribute (C3 case 1). On today's main the example pages pass and
this precondition does not, so the test fails until the build.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EX = "docs/examples/"
PAIRS = [
    ("groundline-weekly-digest.md", "groundline-digest-page.html", "week-2026-11-30"),
    ("groundline-flash-report.md", "groundline-flash-page.html",
     "flash-2026-12-09-who-checks-claims-before-a-designer-publishes"),
    ("groundline-monthly-review.md", "groundline-monthly-page.html", "month-2026-11"),
]
PROFILES = "groundline-profiles-page.html"
WEB = "A webinar repeated the promise and opened a beta waitlist. No ship date was given."
POP = '<span class="pop">'
SENTINEL = [
    ("C1 case 3, certainty tooltip words", "digest",
     [h.edit(POP + "Confirmed: we are confident this is accurate, whoever said it.</span>",
             POP + "Confirmed: a reseller told us, whoever said it.</span>")]),
    ("C3 case 1, hidden stored sentence", "digest", [h.edit("<p>" + WEB + "</p>", "<p hidden>" + WEB + "</p>")]),
]


def examples(root):
    errors = []
    pairs = list(PAIRS)
    raw = h.read_abs(os.path.join(root, EX, PROFILES))
    keys = [n.attrs["data-view"] for n in h.parse(raw).iter()
            if n.attrs.get("data-view") and "data-default" not in n.attrs]
    if not keys:
        errors.append(f"{EX}{PROFILES} has no profile view")
    for k in keys:
        pairs.append((f"groundline-profiles/{k}.md", PROFILES, k))
    for src, page, view in pairs:
        sp, pp = os.path.join(root, EX, src), os.path.join(root, EX, page)
        if not os.path.isfile(sp):
            errors.append(f"{EX}{src} is missing")
            continue
        ok, out = h.run_parity(root, sp, pp, view)
        if not ok:
            errors.append(f"{EX}{page} view {view} does not pass parity against {EX}{src}: {h.short(out)}")
    return errors


def run(root):
    errors = examples(root)
    pre = h.judge(root, SENTINEL)
    if pre:
        errors.append("precondition: the check is not built yet (it must fail these planted pages): "
                      + " | ".join(re.sub(r" on digest-page.html view week-2026-11-30", "", e) for e in pre))
    return errors


if __name__ == "__main__":
    h.main(run)
