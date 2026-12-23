"""C9: every TO FIX line check-data prints is in plain words (rules/
language-guidelines.md Part 4, the operator-message rules): no "ISO", no
semicolon joining two sentences, no second idea glued on after a comma (as
", write Moderate"), a full stop at the end, and a fix named
(a word such as Write, Remove, Add, Use or must). Each names the profile or
the edition it is about, and no TO FIX line is printed twice.

One data folder holds every kind of new-content fault at once:
fixtures/data/new-profile.md (sorrel) with new Signal history rows lacking a
Read date (2026-12-10), a Title (2026-12-11) and a Threat (2026-12-09), a new
row with Threat "🟡 Medium 3/5" (2026-12-05), Reality check items lacking
Verdict and Sources, one with Dated "last autumn" (the review's own example),
one with Dated "October 2026", a "Prepared by" line and a signature line in
the new What changed item; and the new edition fixtures/data/new-edition.md
as outputs/weekly/2026-12-14-weekly-3.md with a Prepared by line, Medium 3/5
and a "Last scan ... x Claude" ending.
The run exits 0 with no MISSHAPED, MISSING or STOP line; every planted row
date and item title is on a TO FIX line (the Medium row may be named by its
line number instead, as the review's example "\"Medium\" as a level on line 5"
does); and every TO FIX line passes the
plain-words check (text in quotes, a value copied from the file, is not
judged).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SRC = "`Self-declared` `✅ Confirmed` release notes"
ROWS = [
    f"| 2026-12-11 | Signal | They added a brand rules library | 🔧 Implement | 🟡 Moderate 3/5 | {SRC} | | 2026-12-12 | |",
    f"| 2026-12-10 | Signal | They added vault exports | 🔧 Implement | 🟡 Moderate 3/5 | {SRC} | | | Vault exports added |",
    f"| 2026-12-09 | Signal | They priced agency seats per brand | 🔧 Implement | | {SRC} | | 2026-12-12 | Agency seats priced per brand |",
    f"| 2026-12-05 | Signal | They added a proof checker | 🔧 Implement | 🟡 Medium 3/5 | {SRC} | | 2026-12-12 | Proof checker added |",
]
PARTS = [("Read", "2026-12-12"), ("Dated", "2026-11-20"), ("Origin", "Self-declared"), ("Certainty", "Confirmed"),
         ("Sources", "[Sorrel help centre](https://sorrel.example/help)"), ("Verdict", "Talk, the gap stays open")]
ITEMS = [
    ("Does the portal check national rules?", "Verdict", None),
    ("Do reviewers get an audit trail?", "Sources", None),
    ("Is proof kept after a campaign?", None, "last autumn"),
    ("Is the vault open to printers?", None, "October 2026"),
]
ITEM_BODY = "Agencies can now store the proof behind a claim next to the artwork.\n"
TITLE = "# Competitive Intelligence Digest #3\n"


def item(title, drop, dated):
    lines = [f"### {title}", "Their help centre answers it for one buyer only.", ""]
    for k, v in PARTS:
        if k == drop:
            continue
        lines.append(f"- {k}: {dated if (k == 'Dated' and dated) else v}")
    return "\n".join(lines) + "\n"


def run(root, scratch):
    errors = []
    profile = h.fixture("new-profile.md")
    for row in reversed(ROWS):
        profile = h.add_row(profile, row)
    for title, drop, dated in ITEMS:
        profile = h.add_reality_item(profile, item(title, drop, dated))
    profile = h.replace_once(profile, ITEM_BODY, ITEM_BODY + "*Prepared by Tamsin Vell.*\n*Tamsin Vell x Claude · 2026-12-12*\n")
    edition = h.replace_once(h.fixture("new-edition.md"), TITLE, TITLE + "\n*Prepared by Tamsin Vell, 14 December 2026.*\n")
    edition = h.replace_once(edition, "🔴 High 4/5", "🟡 Medium 3/5")
    edition += "\n---\n\n*Last scan: December 14, 2026 · Tamsin Vell x Claude*\n"

    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": profile,
                                                           "outputs/weekly/2026-12-14-weekly-3.md": edition}))
    errors += h.not_misshaped(out, code, "a profile and an edition holding every kind of new-content fault")
    lines = h.to_fix_lines(out)
    if not lines:
        errors.append("check-data.py prints no TO FIX line for a profile and an edition holding every kind of "
                      "new-content fault:\n" + h.short(out, 700))
        return errors
    for row in ROWS[:3]:
        date = row.split("|")[1].strip()
        if not any(date in l and "sorrel" in l.lower() for l in lines):
            errors.append(f"no TO FIX line names sorrel and the new row {date}")
    # A Never stored word may name its row by its date or by its line number, as the review's own example does.
    if not any("sorrel" in l.lower() and "medium" in l.lower() and re.search(r"2026-12-05|\bline \d+", l)
               for l in lines):
        errors.append("no TO FIX line names sorrel, Medium and the new row 2026-12-05 (its date or its line)")
    for title, _, _ in ITEMS:
        if not any(title[:25].lower() in l.lower() and "sorrel" in l.lower() for l in lines):
            errors.append(f"no TO FIX line names sorrel and the item '{title}'")
    if not any("2026-12-14-weekly-3" in l for l in lines):
        errors.append("no TO FIX line names the edition 2026-12-14-weekly-3")
    for l in lines:
        if "sorrel" not in l.lower() and "2026-12-14-weekly-3" not in l:
            errors.append(f"a TO FIX line names neither the profile nor the edition it is about: {l}")
        bad = h.plain_faults(l)
        if bad:
            errors.append(f"a TO FIX line is not in plain words ({', '.join(bad)}): {l}")
    seen = set()
    for l in lines:
        if l in seen:
            errors.append(f"a TO FIX line is printed twice: {l}")
        seen.add(l)
    return errors


if __name__ == "__main__":
    h.main(run)
