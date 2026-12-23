"""C3: every Signal history row that is not new and has an empty Talk/Implement (or Grade) cell gets exactly one
TO GRADE line naming its profile file and its date, in old five-column tables too, under ## or ###; a TO GRADE line
never changes the exit code; rows that carry Talk or Implement get none; the monthly reality check and competitor
profile setup tell the run to judge TO GRADE rows once in the write plan, each with a one-line reason.

Run: python3 -I -B tests/tickets/every-row-talk-implement/test_C3.py <pr_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SKILLS = ("skills/monthly-reality-check/SKILL.md", "skills/competitor-profile-setup/SKILL.md")


def files(fill):
    """Three profiles. With fill, every empty Talk/Implement cell carries one, so no TO GRADE line is due.
    Returns (files, expected TO GRADE (file id, date), rows that must get none (file id, date))."""
    t = lambda ti, filled: filled if fill else ti
    claimwise = [  # old five-column table, its fourth column still named Grade (## heading)
        h.old_row("2026-10-28", "Signal", "They listed 12 national transpositions", "Implement"),
        h.old_row("2026-09-15", "Funding", "They raised a seed round", t("", "Implement")),
        h.old_row("2026-08-04", "Signal", "They promised national coverage", "Talk"),
        h.old_row("2026-07-20", "Signal", "They put a claims checklist online", t("", "Implement")),
    ]
    inkhaus = [  # new-form table: one new row, then old rows written before Threat, Story, Read and Title existed
        h.new_row("2026-12-10", "Signal", "They shipped bulk claim checks", t("", "Implement"), "🟡 Moderate 3/5",
                  "Bulk claim checks shipped"),
        h.old_new_form_row("2026-06-11", "Partnership", "They partnered with a print shop", t("", "Implement")),
        h.old_new_form_row("2026-05-02", "Positioning", "Their lede now says claim proof platform", t("", "Talk")),
        h.old_new_form_row("2026-04-01", "Integration", "Their plug-in for design tools went live", "Implement"),
    ]
    sorrel = [  # old five-column table already renamed to Talk/Implement, kept under ### in the Working record
        h.old_row("2026-03-03", "Acquisition", "They bought a small label team", t("", "Implement")),
        h.old_row("2026-02-10", "Senior hire", "They hired a head of product from a rival", t("", "Implement")),
        h.old_row("2026-01-20", "Signal", "They announced agency seats", "Talk"),
    ]
    out = {
        "profiles/claimwise.md": h.profile("claimwise", "Claimwise", h.OLD_HEADER_GRADE, claimwise),
        "profiles/inkhaus.md": h.profile("inkhaus", "Inkhaus", h.NEW_HEADER, inkhaus),
        "profiles/sorrel.md": h.profile("sorrel", "Sorrel", h.OLD_HEADER_TI, sorrel, working_record=True),
    }
    due = [("claimwise", "2026-09-15"), ("claimwise", "2026-07-20"), ("inkhaus", "2026-06-11"),
           ("inkhaus", "2026-05-02"), ("sorrel", "2026-03-03"), ("sorrel", "2026-02-10")]
    none = [("claimwise", "2026-10-28"), ("claimwise", "2026-08-04"), ("inkhaus", "2026-04-01"),
            ("inkhaus", "2026-12-10"), ("sorrel", "2026-01-20")]
    return out, due, none


def grade_lines(out, cid, date):
    return [l for l in h.state_lines(out, "TO GRADE") if h.names_file(l, cid) and h.names_date(l, date)]


def skill_errors(root):
    errs = []
    for rel in SKILLS:
        text = h.read(root, rel)
        paras = [p for p in re.split(r"\n\s*\n", text) if "TO GRADE" in p and re.search(r"\breason\b", p, re.I)]
        if not paras:
            errs.append(f"{rel} has no paragraph that names TO GRADE rows and the one-line reason each one gets "
                        f"(the words 'TO GRADE' and 'reason' in one paragraph)")
    return errs


def run(root, scratch):
    errs = []
    f, due, none = files(fill=False)
    code, out = h.check_data(root, h.data_folder(scratch, f))
    for cid, date in due:
        lines = grade_lines(out, cid, date)
        if len(lines) != 1:
            errs.append(f"the old row {date} of {cid}.md has an empty Talk/Implement cell: want exactly one TO GRADE "
                        f"line naming {cid} and {date}, got {len(lines)}" + (f": {lines}" if lines else ""))
    for cid, date in none:
        lines = grade_lines(out, cid, date)
        if lines:
            errs.append(f"the row {date} of {cid}.md is new or carries Talk or Implement, yet a TO GRADE line names "
                        f"it: {lines[0]}")
    pl = h.profiles_line(out)
    if pl is None or pl.startswith("MISSHAPED"):
        errs.append(f"the Competitor Profiles line is missing or MISSHAPED; a TO GRADE line is upkeep, never a "
                    f"misshaped store: {pl!r}")

    f2, _, _ = files(fill=True)
    code2, out2 = h.check_data(root, h.data_folder(scratch, f2))
    if h.state_lines(out2, "TO GRADE"):
        errs.append(f"control: every row carries Talk or Implement, yet check-data prints a TO GRADE line: "
                    f"{h.state_lines(out2, 'TO GRADE')[0]}")
    if code2 != 0:
        errs.append(f"control: check-data exits {code2} on a folder where every row carries Talk or Implement. "
                    f"Output: {h.short(out2)}")
    if code != code2:
        errs.append(f"check-data exits {code} with TO GRADE lines and {code2} without; a TO GRADE line is upkeep, "
                    f"never a failure, so the exit code must not change")
    if errs:
        errs.append("Output with empty cells: " + h.short(out, 1500))
    errs += skill_errors(root)
    return errs


if __name__ == "__main__":
    h.main(run)
