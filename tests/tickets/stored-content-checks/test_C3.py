"""C3: scripts/check-data.py prints a TO FIX line for a new-form item whose
Dated value is not one of the forms the data contract allows: a day
(2026-10-19), a month (2026-10) or the word `undated`. Such a fault never
makes the store misshaped: exit 0, no MISSHAPED, MISSING or STOP line.

The contract does not state these forms on main (it says only "Dates are
ISO", while templates/competitor-profile-template.md allows a month and
undated), so the build adds them: a line of docs/data-contract.md holds
"Dated", "undated" and a month form (`2026-10`, `YYYY-MM` or the word month).

Fixture fixtures/data/new-profile.md uses all three allowed forms (Dated
2026-12-08 in What changed, 2026-11 in Reality check, undated in What they
actually do) and exits 0 with no TO FIX line. Planted: five complete Reality
check items whose Dated reads October 2026, 2026/10/19, 19 Oct 2026, Q4 2026
and "page modified 2026-10-01". Together they exit 0 with no MISSHAPED,
MISSING or STOP line, and for each a TO FIX line holds sorrel, the item's
title (first 25 characters) and "Dated".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# Correction 2026-12-20 (ticket every-row-talk-implement): every Signal history row carries Talk or Implement,
# corporate events included. The fixture's new Acquisition row 2026-12-02 (Read and Title filled) has an empty
# Talk/Implement cell, which is now a TO FIX fault, so the clean profile grades it Implement here. The fixture
# file stays as it is, so the other tests of this folder stay byte-identical to main.
ACQ_BARE = "| 2026-12-02 | Acquisition | They bought a small label-checking team | | |"
ACQ_GRADED = "| 2026-12-02 | Acquisition | They bought a small label-checking team | 🔧 Implement | |"


def clean_profile():
    """fixtures/data/new-profile.md with its Acquisition row graded Implement (Threat still empty)."""
    return h.replace_once(h.fixture("new-profile.md"), ACQ_BARE, ACQ_GRADED)

CASES = [
    ("Is the vault open to printers?", "October 2026"),
    ("Do brand teams approve each claim?", "2026/10/19"),
    ("Is the review queue shared?", "19 Oct 2026"),
    ("Do agencies pay per seat?", "Q4 2026"),
    ("Is proof kept after a campaign?", "page modified 2026-10-01"),
]


def item(title, dated):
    return (f"### {title}\nTheir help centre answers it for one buyer only.\n\n"
            f"- Read: 2026-12-12\n- Dated: {dated}\n- Origin: Self-declared\n- Certainty: Confirmed\n"
            f"- Sources: [Sorrel help centre](https://sorrel.example/help)\n"
            f"- Verdict: Talk, the gap stays open for agencies\n")


def run(root, scratch):
    errors = []
    contract = h.read(root, h.CONTRACT)
    if not any("Dated" in l and re.search(r"\bundated\b", l)
               and re.search(r"\b\d{4}-\d{2}\b(?!-\d)|YYYY-MM|\bmonth\b", l, re.I)
               for l in contract.splitlines()):
        errors.append("docs/data-contract.md has no line stating the allowed Dated forms "
                      "(a line holding Dated, undated and a month form such as 2026-10)")
    clean = clean_profile()
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": clean}))
    if code != 0 or h.to_fix_lines(out):
        errors.append(f"check-data.py on items dated 2026-12-08, 2026-11 and undated exits {code}; it must exit 0 and "
                      "print no TO FIX line:\n" + h.short(out))
    planted = clean
    for title, dated in CASES:
        planted = h.add_reality_item(planted, item(title, dated))
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": planted}))
    errors += h.not_misshaped(out, code, "items with a Dated value in no allowed form")
    for title, dated in CASES:
        if not h.to_fix(out, "sorrel", title[:25], "Dated"):
            errors.append(f"no TO FIX line reports the item '{title}' of sorrel for its Dated value '{dated}'")
    if errors and code is not None:
        errors.append("check-data.py printed:\n" + h.short(out, 900))
    return errors


if __name__ == "__main__":
    h.main(run)
