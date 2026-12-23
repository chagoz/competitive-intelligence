"""C1: unconfirmed competitors that share a reason are stored and drawn as
one row naming them, on every page kind; the rule is written and the stored
check takes it.

Asserts:
 1. templates/digest-template-structure.md, its Other competitors paragraph
    (the paragraph opening with "**Other competitors.**", up to the next
    paragraph opening with a bold title ending in a period, or the next
    heading): holds a grouped Unconfirmed example ("<A>, <B> · Unconfirmed
    · <note>", names may be placeholders), names the reason ("reason"), and
    still shows a Quiet row naming one competitor.
 2. docs/design-system.md, its L2 row (the table line opening "| L2 |"):
    names the reason ("reason") and says each name links to its profile
    ("profile").
 3. templates/read-layer-adapters.md still draws the Other competitors
    stored form from the stored words: a line naming "Other competitors"
    and "stored" (the Notion and file layers draw it as stored).
 4. `digest_check.py payload` on the weekly example
    (docs/examples/groundline-weekly-digest.md) with its Other competitors
    rows replaced by:
    a. Halden & Moor Quiet, then "*Fernwood Advisory, Verdant ·
       Unconfirmed · Their sites could not be read, so quiet is not
       confirmed.*": passes;
    b. Halden & Moor Quiet, then Fernwood Advisory and Verdant as two
       Unconfirmed rows with the same note: fails;
    c. Halden & Moor Quiet, then Fernwood Advisory and Verdant as two
       Unconfirmed rows with different notes: passes;
    d. "*Halden & Moor, Verdant · Quiet · Last signal 30 September
       2026.*" (a grouped Quiet row), then Fernwood Advisory Unconfirmed:
       fails.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

QUIET = "*Halden & Moor · Quiet · Last signal 30 September 2026.*"
CASES = [
    ("a grouped Unconfirmed row", True,
     [QUIET, "*Fernwood Advisory, Verdant · Unconfirmed · Their sites could not be read, so quiet is not confirmed.*"]),
    ("two Unconfirmed rows sharing a reason", False,
     [QUIET, "*Fernwood Advisory · Unconfirmed · Its site could not be read, so quiet is not confirmed.*",
      "*Verdant · Unconfirmed · Its site could not be read, so quiet is not confirmed.*"]),
    ("two Unconfirmed rows with different reasons", True,
     [QUIET, "*Fernwood Advisory · Unconfirmed · Its blog could not be read, so quiet is not confirmed.*",
      "*Verdant · Unconfirmed · What opened on its site carries no dates, so quiet is not confirmed.*"]),
    ("a grouped Quiet row", False,
     ["*Halden & Moor, Verdant · Quiet · Last signal 30 September 2026.*",
      "*Fernwood Advisory · Unconfirmed · Its blog could not be read, so quiet is not confirmed.*"]),
]


def paragraph(body, opener):
    lines = body.splitlines()
    for i, l in enumerate(lines):
        if l.strip().startswith(opener):
            out = [l]
            for m in lines[i + 1:]:
                if re.match(r"\*\*[^*]+\.\*\*", m.strip()) or m.startswith("#"):
                    break
                out.append(m)
            return "\n".join(out)
    return None


def docs_part(root):
    errors = []
    st = paragraph(h.read(root, h.STRUCTURE), "**Other competitors.**")
    if st is None:
        errors.append(f"{h.STRUCTURE} has no '**Other competitors.**' paragraph")
    else:
        if not h.GROUPED_EXAMPLE.search(st):
            errors.append(f"{h.STRUCTURE}: the Other competitors paragraph shows no grouped Unconfirmed row "
                          "('*<A>, <B> · Unconfirmed · <note>*')")
        if not re.search(r"\breason\b", st, re.I):
            errors.append(f"{h.STRUCTURE}: the Other competitors paragraph does not say that unconfirmed "
                          "competitors sharing a reason share one row")
        if not re.search(r"\*[^*·,\n]+ · Quiet · [^*\n]{3,}\*", st):
            errors.append(f"{h.STRUCTURE}: the Other competitors paragraph no longer shows a Quiet row naming one competitor")
    l2 = [l for l in h.read(root, h.DESIGN).splitlines() if l.startswith("| L2 |")]
    if not l2:
        errors.append(f"{h.DESIGN} has no L2 row")
    else:
        if not re.search(r"\breason\b", l2[0], re.I):
            errors.append(f"{h.DESIGN}: the L2 row does not say that unconfirmed competitors sharing a reason are one row")
        if not re.search(r"\bprofile", l2[0], re.I):
            errors.append(f"{h.DESIGN}: the L2 row does not say each name in a row links to its own profile")
    ad = h.read(root, h.ADAPTERS).splitlines()
    if not any("Other competitors" in l and re.search(r"\bstored\b", l, re.I) for l in ad):
        errors.append(f"{h.ADAPTERS}: no line draws the Other competitors stored form from the stored words")
    return errors


def payload_part(root):
    errors = []
    md = h.read(root, h.WEEKLY_MD)
    ok, out = h.payload(root, h.path(root, h.WEEKLY_MD))
    if not ok:
        return [f"digest_check.py payload fails on the unmodified {h.WEEKLY_MD}:\n" + h.short(out, 400)]
    with h.Scratch() as s:
        for i, (what, want, rows) in enumerate(CASES, 1):
            ok, out = h.payload(root, s.write(f"case-{i}.md", h.replace_rows(md, rows)))
            if want and not ok:
                errors.append(f"digest_check.py payload rejects {what}; it must pass:\n" + h.short(out, 400))
            if not want and ok:
                errors.append(f"digest_check.py payload takes {what}; it must fail")
    return errors


def run(root):
    errors = docs_part(root)
    try:
        errors += payload_part(root)
    except h.Fail as e:
        errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
