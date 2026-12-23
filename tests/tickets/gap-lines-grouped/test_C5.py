"""C5: the page check passes on the monthly example and fails when the
grouped gap line on the page no longer matches the stored one.

Run from <pr_root> as `python3 -I -B skills/weekly-digest/digest_check.py
parity docs/examples/groundline-monthly-review.md --rendered <page copy>
--view <edition view key>` (exit 0 and a PASS line is a pass). The page
copies are written to a temp folder outside <pr_root>.
The grouped line is the first grey line with the alert icon in the page's
Theme Watch block that reads "<Word>, <reason>: <A>, <B>[, ...]." with two
or more names (see harness.py).
Asserts:
 1. Parity passes on an unmodified copy of the page.
 2. Parity fails on each planted copy:
    a. a name dropped: the last name taken out of the grouped line;
    b. a name added: ", Packaging claims" added after the last name;
    c. a name changed: the first name replaced by "Packaging claims";
    d. split: the grouped line replaced by one grey line with the alert
       icon per name, each "<Word>: <name>, <reason>." (the stored review
       still holds one grouped line).
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EXTRA = "Packaging claims"


def rewrite(raw, node, text):
    """Replace the words of a grey line, keeping its tag and its icon."""
    seg = raw[node.start:node.end]
    svg_end = seg.find("</svg>")
    head = seg[:svg_end + len("</svg>")] if svg_end >= 0 else seg[:seg.find(">") + 1]
    close = seg.rfind("</")
    return raw[:node.start] + head + text + seg[close:] + raw[node.end:]


def grouped_text(g, names):
    return f"{g['word']}, {g['reason']}: {', '.join(names)}."


def cases(raw):
    _, _, alerts = h.drawn_theme_watch(raw)
    hit = next(((n, h.gap(t)) for n, t in alerts if h.gap(t) and h.gap(t)["grouped"]), None)
    if hit is None:
        raise h.Fail(f"{h.MONTHLY_PAGE}: the Theme Watch block draws no grouped gap line "
                     f"('<Word>, <reason>: <A>, <B>.') to plant a change on; drawn: {[t for _, t in alerts]}")
    node, g = hit
    names = g["names"]
    out = []
    dropped = names[:-1]
    out.append(("grouped gap line with its last name dropped",
                rewrite(raw, node, grouped_text(g, dropped) if len(dropped) > 1
                        else f"{g['word']}: {dropped[0]}, {g['reason']}.")))
    out.append(("grouped gap line with a name added", rewrite(raw, node, grouped_text(g, names + [EXTRA]))))
    out.append(("grouped gap line with its first name changed",
                rewrite(raw, node, grouped_text(g, [EXTRA] + names[1:]))))
    seg = raw[node.start:node.end]
    singles = ""
    for n in names:
        one = rewrite(seg, h.parse(seg).elements()[0], f"{g['word']}: {n}, {g['reason']}.")
        singles += one
    out.append(("grouped gap line split back into one line per theme", raw[:node.start] + singles + raw[node.end:]))
    return out


def run(root):
    errors = []
    raw = h.read(root, h.MONTHLY_PAGE)
    h.read(root, h.MONTHLY_MD)
    if not os.path.isfile(h.path(root, h.CHECK)):
        return [f"{h.CHECK} is missing"]
    key = h.edition_view(h.parse(raw), h.MONTHLY_PAGE, "monthly").attrs["data-view"]
    md = h.path(root, h.MONTHLY_MD)
    with h.Scratch() as s:
        ok, out = h.parity(root, md, s.write("base.html", raw), key)
        if not ok:
            errors.append(f"parity fails on the unmodified {h.MONTHLY_PAGE} --view {key}; it must pass:\n" + h.short(out, 500))
        try:
            planted = cases(raw)
        except h.Fail as e:
            return errors + [str(e)]
        if errors:
            return errors
        for i, (what, text) in enumerate(planted, 1):
            if text == raw:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, md, s.write(f"case-{i}.html", text), key)
            if ok:
                errors.append(f"case {i}: parity passes on the monthly page with its {what} (--view {key}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
