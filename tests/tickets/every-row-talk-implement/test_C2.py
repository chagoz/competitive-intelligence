"""C2: a new Signal history row with an empty Talk/Implement cell gets a TO FIX line naming its date and the
words "Talk or Implement", whatever its Type; a new Partnership row carrying Implement with an empty Threat gets
neither that line nor a threat fault; TO FIX lines still leave the exit code at 0.

Run: python3 -I -B tests/tickets/every-row-talk-implement/test_C2.py <pr_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# New rows with an empty Talk/Implement cell: (date, type, what happened, threat, title).
EMPTY = [
    ("2026-12-10", "Partnership", "They signed a partnership with a label printer", "", "Label printer partnership"),
    ("2026-12-09", "Positioning", "Their press lede now says claim proof platform", "", "Now a claim proof platform"),
    ("2026-12-08", "Signal", "They shipped bulk claim checks", "🟡 Moderate 3/5", "Bulk claim checks shipped"),
    ("2026-12-07", "Funding", "They raised a seed round from outside investors", "", "Seed round raised"),
]
# New rows that carry Talk or Implement: (date, type, what, ti, threat, title).
CARRY = [
    ("2026-12-05", "Partnership", "Their partnership with a print shop is live for customers", "Implement", "",
     "Print shop partnership live"),
    ("2026-12-04", "Signal", "They promised a proof vault next year", "Talk", "⚪ Low 2/5", "Proof vault promised"),
]


def rows(fill=False):
    out = []
    for date, typ, what, threat, title in EMPTY:
        ti = ("Talk" if typ == "Positioning" else "Implement") if fill else ""
        out.append(h.new_row(date, typ, what, ti, threat, title))
    for date, typ, what, ti, threat, title in CARRY:
        out.append(h.new_row(date, typ, what, ti, threat, title))
    return out


def folder(scratch, fill):
    return h.data_folder(scratch, {
        "profiles/inkhaus.md": h.profile("inkhaus", "Inkhaus", h.NEW_HEADER, rows(fill)),
    })


def ti_fix_lines(out, date):
    return [l for l in h.state_lines(out, "TO FIX") if h.names_date(l, date) and re.search(r"Talk or Implement", l, re.I)]


def run(root, scratch):
    errs = []
    code, out = h.check_data(root, folder(scratch, fill=False))
    for date, typ, *_ in EMPTY:
        if not ti_fix_lines(out, date):
            errs.append(f"the new {typ} row {date} has an empty Talk/Implement cell but no TO FIX line names its date "
                        f"with the words 'Talk or Implement'")
    for date, typ, *_ in CARRY:
        bad = [l for l in h.state_lines(out, "TO FIX") if h.names_date(l, date)]
        if bad:
            errs.append(f"the new {typ} row {date} carries Talk or Implement (and, for Partnership, an empty Threat, "
                        f"which a company event keeps) yet gets a TO FIX line: {bad[0]}")
    pl = h.profiles_line(out)
    if pl is None or pl.startswith("MISSHAPED"):
        errs.append(f"the Competitor Profiles line is missing or MISSHAPED; an empty Talk/Implement on a new row is "
                    f"a TO FIX line, never a misshaped store: {pl!r}")
    if code != 0:
        errs.append(f"check-data exits {code} with only TO FIX lines; a TO FIX line never changes the exit code "
                    f"(0 today). Output: {h.short(out)}")
    if errs:
        errs.append("Output: " + h.short(out, 1500))

    # Control: the same rows with every cell filled give no Talk or Implement TO FIX line and exit 0.
    code2, out2 = h.check_data(root, folder(scratch, fill=True))
    for date, typ, *_ in EMPTY + CARRY:
        bad = ti_fix_lines(out2, date)
        if bad:
            errs.append(f"control: the new {typ} row {date} carries Talk or Implement yet a TO FIX line asks for it: {bad[0]}")
    if code2 != 0:
        errs.append(f"control: check-data exits {code2} on a folder whose new rows are complete. Output: {h.short(out2)}")
    return errs


if __name__ == "__main__":
    h.main(run)
