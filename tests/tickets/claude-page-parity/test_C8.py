"""C8: on the example profiles page, every profile point that stores a Dated
part shows that date in its source line, linked source or not.

For every profile view of docs/examples/groundline-profiles-page.html (every
view other than the home, the one with data-default), the stored profile
docs/examples/groundline-profiles/<view key>.md is read, and every point
(a `### title` block) holding a `- Dated: YYYY-MM-DD` part is mapped to the
page by the text it holds (harness.point_on_page): its section is the
<section> or class "sec" element whose text starts with the stored section
name; the point is the innermost element there holding its title, its
origin and its first source's name; its source line is the innermost
element inside the point holding the origin and the source name. The
source line's text (tooltips included, since a tooltip is how a linked
source shows its date today, "Dated 25 Nov 2026") must show the stored date
in any reasonable form (25 Nov 2026, 25 November 2026, Nov 25, 2026,
2026-11-25, 25/11/2026); a "Read <date>" does not count as the Dated date.

The bug this guards: a point whose source has no link (sorrel's "Head of
Legal Content role posted in Germany", Sources: Sorrel careers page, Dated:
2026-11-25) shows its date nowhere on the page.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    raw = h.read(root, h.PROFILES_PAGE)
    doc = h.parse(raw)
    keys = h.profile_keys(doc)
    if not keys:
        return [f"{h.PROFILES_PAGE} has no profile view (data-view without data-default)"]
    errors, checked = [], 0
    for k in keys:
        rel = f"{h.PROFILES_DIR}/{k}.md"
        if not os.path.isfile(h.path(root, rel)):
            errors.append(f"profile view {k}: {rel} is missing")
            continue
        v = h.view(doc, k, h.PROFILES_PAGE)
        for p in h.dated_points(h.read(root, rel)):
            checked += 1
            try:
                _, line = h.point_on_page(v, p, h.PROFILES_PAGE)
            except h.Fail as e:
                errors.append(str(e))
                continue
            if not h.shows_date(line.text(), p["date"]):
                kind = "linked" if p["linked"] else "unlinked"
                errors.append(f"profile view {k}: point {p['title']!r} ({p['section']}, {kind} source "
                              f"{p['source']!r}) stores Dated {p['date'].isoformat()} but its source line "
                              f"does not show it: {line.text()!r}")
    if not checked and not errors:
        errors.append("no stored profile point holds a Dated part, so nothing was checked")
    return errors


if __name__ == "__main__":
    h.main(run)
