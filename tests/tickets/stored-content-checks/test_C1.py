"""C1: in a profile whose Signal history table is in the new form (the nine
columns Date, Type, What happened, Talk/Implement, Threat, Source, Story, Read,
Title), scripts/check-data.py prints a TO FIX line for every new row with an
empty Title, Read or Threat cell, naming the profile, the row and the fix.
Such a fault never makes the store misshaped: the exit code stays 0 and no
MISSHAPED, MISSING or STOP line is printed (the lane owner's change after the
operator-message review, criteria.md).

A row of a new-form table is new when any of its new-form cells (Threat,
Story, Read, Title) is filled; a row with all four empty is old (written
before those columns existed) and never fails. The table is ordered by Date,
the source's own date, so a new row can sit below old rows.

Fixture fixtures/data/new-profile.md (Sorrel, invented): a new-form table with
a full Signal row, an Acquisition row graded Implement with an empty Threat
(a corporate event type is never scored, data contract, but carries Talk or
Implement like every row since the ticket every-row-talk-implement; the
fixture file leaves it empty and clean_profile grades it), then two
old rows below with empty Threat, Story, Read and Title.
- Clean: the fixture exits 0 and prints no TO FIX line.
- Clean, older-dated new row: a complete new row dated 2026-08-20 added at the
  bottom, below the two old rows (its source is older than theirs). Exits 0
  and no line names an old row (2026-10-14, 2026-09-03).
- Planted faults, one data folder each, a new row added at the top of the
  table: empty Read (2026-12-10), empty Title (2026-12-11), empty Threat on a
  Signal row (2026-12-09), empty Threat on an Event row (2026-12-07). Each
  exits 0 with no MISSHAPED, MISSING or STOP line, and one TO FIX line holds
  the profile's name (sorrel), the row's date and the empty column's name.
- Planted, older-dated: the 2026-08-20 row at the bottom with an empty Threat.
  Exits 0, a TO FIX line holds sorrel, 2026-08-20 and Threat, no line names an
  old row.
- Planted, freshly widened table: fixtures/data/upgraded-profile.md
  (Claimwise, an old five-column table widened as the template says, with
  one new row 2026-12-03) with that row's Read emptied. Exits 0, a TO FIX line holds
  claimwise, 2026-12-03 and Read, no fault line names an old row (2026-10-28,
  2026-09-15). "No line names an old row" means no line other than a TO GRADE
  line: the old Funding row 2026-09-15 has no Talk or Implement, and since the
  ticket every-row-talk-implement check-data may list it on a TO GRADE line
  (upkeep, exit code unchanged, never MISSHAPED). A TO FIX, MISSHAPED, MISSING,
  STOP or detail line naming an old row still fails, as does any other line.
- Signal history under a `###` heading: real profiles keep the table inside
  the Working record as `### 📒 Signal history` (under a `#### **Working
  record ...**` line). fixtures/data/working-record-profile.md (Claimwise)
  holds such a widened table, Grade kept, with one complete new row
  2026-12-03 and three old rows. Clean, it exits 0, no TO FIX line, and no
  line names an old row. With the new row's Read emptied, it exits 0, a TO
  FIX line holds claimwise, 2026-12-03 and Read, no line names an old row
  (2026-10-28, 2026-09-15, 2026-05-20).
Exit 0 pass, 1 fail.
"""
import os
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

SRC = "`Self-declared` `✅ Confirmed` release notes"
FAULTS = [
    ("2026-12-10", "Read",
     f"| 2026-12-10 | Signal | They added vault exports | 🔧 Implement | 🟡 Moderate 3/5 | {SRC} | | | Vault exports added |"),
    ("2026-12-11", "Title",
     f"| 2026-12-11 | Signal | They added a brand rules library | 🔧 Implement | 🟡 Moderate 3/5 | {SRC} | | 2026-12-12 | |"),
    ("2026-12-09", "Threat",
     f"| 2026-12-09 | Signal | They priced agency seats per brand | 🔧 Implement | | {SRC} | | 2026-12-12 | Agency seats priced per brand |"),
    ("2026-12-07", "Threat",
     f"| 2026-12-07 | Event | They hosted a webinar on claim proof | 🗣️ Talk | | {SRC} | | 2026-12-12 | Webinar on claim proof |"),
]


OLDER = (f"| 2026-08-20 | Signal | They piloted vault exports with one agency | 🔧 Implement | 🟡 Moderate 3/5 | {SRC} | "
         "| 2026-12-12 | Vault exports piloted with one agency |")
OLDER_NO_THREAT = (f"| 2026-08-20 | Signal | They piloted vault exports with one agency | 🔧 Implement | | {SRC} | "
                   "| 2026-12-12 | Vault exports piloted with one agency |")
LAST_OLD = ("| 2026-09-03 | Signal | They announced agency seats | 🗣️ Talk | | `Self-declared` `🟠 Reported` blog "
            "| | | |\n")


def add_bottom(profile, row):
    """Add a row at the bottom of Sorrel's table, below the old rows (ordered by Date, oldest last)."""
    return h.replace_once(profile, LAST_OLD, LAST_OLD + row + "\n")


def names_old(out, dates):
    """Lines naming an old row. A TO GRADE line is upkeep, not a fault (an old row with no Talk or Implement,
    ticket every-row-talk-implement): it may name an old row. Every other line, TO FIX, MISSHAPED, MISSING,
    STOP and detail lines included, may not."""
    return [l.strip() for l in (out or "").splitlines()
            if any(d in l for d in dates) and not l.strip().startswith("TO GRADE")]


def clean_case(out, code, what):
    errors = []
    if code != 0:
        errors.append(f"check-data.py on {what} exits {code}; it must exit 0:\n" + h.short(out))
    if h.to_fix_lines(out):
        errors.append(f"check-data.py on {what} prints a TO FIX line; it has nothing to fix: " + h.to_fix_lines(out)[0])
    return errors


def run(root, scratch):
    errors = []
    clean = clean_profile()
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": clean}))
    errors += clean_case(out, code, "a clean new-form profile (an Acquisition row graded Implement with no Threat and old rows with "
                                    "empty Read, Title and Threat are correct)")
    for date, col, row in FAULTS:
        code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": h.add_row(clean, row)}))
        errors += h.not_misshaped(out, code, f"a new Signal history row {date} with an empty {col} cell")
        if not h.to_fix(out, "sorrel", date, col):
            errors.append(f"check-data.py prints no TO FIX line naming sorrel, row {date} and its empty {col} cell:\n"
                          + h.short(out, 400))

    old_rows = ("2026-10-14", "2026-09-03")
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": add_bottom(clean, OLDER)}))
    errors += clean_case(out, code, "a new-form profile whose complete new row 2026-08-20 sits below the old rows "
                                    "(the table is ordered by the source's date)")
    if names_old(out, old_rows):
        errors.append("check-data.py names an old row below which a complete new row sits: " + names_old(out, old_rows)[0])
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": add_bottom(clean, OLDER_NO_THREAT)}))
    errors += h.not_misshaped(out, code, "a new Signal row 2026-08-20 below the old rows with an empty Threat")
    if not h.to_fix(out, "sorrel", "2026-08-20", "Threat"):
        errors.append("check-data.py on a new Signal row 2026-08-20 below the old rows with an empty Threat prints no "
                      "TO FIX line naming sorrel, the row and Threat:\n" + h.short(out, 400))
    if names_old(out, old_rows):
        errors.append("check-data.py names an old row (all new-form cells empty) above an older-dated new row: "
                      + names_old(out, old_rows)[0])

    up = h.replace_once(h.fixture("upgraded-profile.md"), "| 2026-12-12 | Filing tracker", "| | Filing tracker")
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/claimwise.md": up}))
    errors += h.not_misshaped(out, code, "a freshly widened table whose only new row 2026-12-03 has no Read date")
    if not h.to_fix(out, "claimwise", "2026-12-03", "Read"):
        errors.append("check-data.py on a freshly widened table whose only new row 2026-12-03 has no Read date prints "
                      "no TO FIX line naming claimwise, the row and Read:\n" + h.short(out, 400))
    if names_old(out, ("2026-10-28", "2026-09-15")):
        errors.append("check-data.py names an old row of a freshly widened table: "
                      + names_old(out, ("2026-10-28", "2026-09-15"))[0])

    # Signal history kept under a ### heading, inside the Working record.
    wr_old = ("2026-10-28", "2026-09-15", "2026-05-20")
    wr = h.fixture("working-record-profile.md")
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/claimwise.md": wr}))
    errors += clean_case(out, code, "a profile whose widened `### 📒 Signal history` table (inside the Working record) "
                                    "has one complete new row")
    if names_old(out, wr_old):
        errors.append("check-data.py names an old row of a `### 📒 Signal history` table: " + names_old(out, wr_old)[0])
    wr_bad = h.replace_once(wr, "| 2026-12-12 | Filing tracker", "| | Filing tracker")
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/claimwise.md": wr_bad}))
    errors += h.not_misshaped(out, code, "a widened `### 📒 Signal history` table whose new row 2026-12-03 has no Read date")
    if not h.to_fix(out, "claimwise", "2026-12-03", "Read"):
        errors.append("check-data.py on a widened `### 📒 Signal history` table (inside the Working record) whose new "
                      "row 2026-12-03 has no Read date prints no TO FIX line naming claimwise, the row and Read:\n"
                      + h.short(out, 400))
    if names_old(out, wr_old):
        errors.append("check-data.py names an old row of a `### 📒 Signal history` table: " + names_old(out, wr_old)[0])
    return errors


if __name__ == "__main__":
    h.main(run)
