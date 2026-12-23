"""C3: a new edition that writes a date month first ("October 20, 2026") gets a TO FIX line; older editions keep
their words.

Run: python3 -I -B tests/tickets/stories-counts-match/test_C3.py <pr_root>
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FOUND = "October 20, 2026"
FIX = "20 October 2026"


def edition(number, date_text):
    return f"""# Competitive Intelligence Digest #{number}

*A quiet week, one change from a direct competitor.*

---

## 🎯 Three things to remember

**Sorrel opened its evidence vault to agencies**\\
Agencies can now store the proof behind a claim next to the artwork. 🔧 Implement · 🔴 High 4/5.
[Self-declared], Sorrel release notes, {date_text}.
"""


def to_fix_lines(out):
    return [l.strip() for l in (out or "").splitlines() if l.strip().startswith("TO FIX")]


def run(root, scratch):
    errs = []
    rows = h.guideline_table(root, "Never stored")
    if rows is None:
        errs.append(f"{h.GUIDELINES} has no '### Never stored' heading")
    elif not any(kind == "date" for _, kind, _ in rows):
        errs.append(f"{h.GUIDELINES}, Never stored: no row of kind `date` (the month-first date form); kinds found: "
                    + ", ".join(sorted({k for _, k, _ in rows})))

    since = h.new_editions_from(root)

    def fixes_for(name, date_text, number):
        """Check a data folder holding one edition; return (TO FIX lines, output)."""
        code, out = h.check_data(root, h.data_folder(scratch, {f"outputs/weekly/{name}": edition(number, date_text)}))
        if code is None:
            errs.append(f"check-data timed out on {name}")
        return to_fix_lines(out), out

    # A new edition (dated on the contract's new-editions date) writing the date month first.
    name = f"{since.isoformat()}-weekly.md"
    fixes, out = fixes_for(name, FOUND, 5)
    if not [l for l in fixes if FOUND in l and FIX in l]:
        errs.append(f"the new edition {name} writes '{FOUND}', yet no TO FIX line names it with the fix '{FIX}'. "
                    f"TO FIX lines: {fixes or 'none'}. Output: {h.short(out, 500)}")

    # An older edition keeps its words.
    name = f"{(since - datetime.timedelta(days=35)).isoformat()}-weekly.md"
    fixes, _ = fixes_for(name, FOUND, 1)
    if fixes:
        errs.append(f"the edition {name}, older than {since}, keeps its words, yet it gets a TO FIX line: {fixes[0]}")

    # A new edition writing the day first.
    name = f"{(since + datetime.timedelta(days=7)).isoformat()}-weekly.md"
    fixes, _ = fixes_for(name, FIX, 6)
    if fixes:
        errs.append(f"the new edition {name} writes '{FIX}', yet it gets a TO FIX line: {fixes[0]}")
    return errs


if __name__ == "__main__":
    h.main(run)
