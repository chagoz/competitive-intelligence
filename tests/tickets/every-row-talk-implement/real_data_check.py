"""Real-data check for C3, run by hand, not by CI (not a test_Cn.py file).

Usage: python3 -I -B tests/tickets/every-row-talk-implement/real_data_check.py <pr_root> [<profiles folder>]

Copies a real profiles folder (default: the operator's snapshot path below) to a temp folder, runs
scripts/migrate-profiles.py on the copy with --write, wraps it in a data folder built from empty stores, runs
scripts/check-data.py on it, and checks that every Signal history row that is not new and has an empty
Talk/Implement cell gets a TO GRADE line naming its profile file and its date, that a company-event row
(Partnership) is among them, and that the exit code is the same as without the TO GRADE lines (0 here: the
copied profiles are well shaped). Nothing is written outside the temp folder and the real folder is never
changed. The real data is private: it is never copied into the repository and this script names no company;
it prints file names and dates only.

Exit 0 pass, 1 fail, 0 with a SKIP line when the folder is not there (CI has no access to it).
"""
import os
import re
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

DEFAULT = "/mnt/project-files/page-check-runs-2026-12-13/weekly/data/profiles"


def expected(folder):
    """(file, date, type) of every row with an empty Talk/Implement cell that is not new, read here from the
    migrated copy: a table under a heading that holds 'Signal history', its fourth column Talk/Implement."""
    rows = []
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".md"):
            continue
        header, in_table = None, False
        for line in open(os.path.join(folder, fn), encoding="utf-8-sig"):
            if line.startswith("#"):
                in_table, header = "Signal history" in line and line.startswith(("## ", "### ")), None
                continue
            if not in_table or not line.strip().startswith("|"):
                if header is not None and not line.strip().startswith("|") and line.strip():
                    in_table = False
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                header = [c.lower() for c in cells]
                continue
            if all(set(c) <= set("-: ") for c in cells):
                continue
            if len(header) < 4 or header[3] != "talk/implement" or len(cells) < 4:
                continue
            new = len(header) >= 9 and any(i < len(cells) and cells[i] for i in (4, 7, 8))
            if not new and not cells[3].strip("` "):
                rows.append((fn[:-3], cells[0], cells[1]))
    return rows


def main():
    if len(sys.argv) not in (2, 3):
        print(__doc__.strip())
        return 1
    root = os.path.realpath(sys.argv[1])
    src = sys.argv[2] if len(sys.argv) == 3 else DEFAULT
    if not os.path.isdir(src):
        print(f"SKIP real-data check: {src} is not there (no access to the real snapshot here).")
        return 0
    scratch = tempfile.mkdtemp(prefix="erti-real-")
    try:
        data = h.data_folder(scratch, {})
        prof = os.path.join(data, "profiles")
        shutil.rmtree(prof)
        shutil.copytree(src, prof)
        code, out = h.migrate(root, prof)
        if code != 0:
            print(f"FAIL migrate-profiles exits {code}: {h.short(out)}")
            return 1
        want = expected(prof)
        code, out = h.check_data(root, data)
        lines = h.state_lines(out, "TO GRADE")
        errs = []
        missing = [(f, d, t) for f, d, t in want if not any(h.names_file(l, f) and h.names_date(l, d) for l in lines)]
        if missing:
            errs.append(f"{len(missing)} of {len(want)} row(s) with an empty Talk/Implement cell get no TO GRADE line, "
                        "for example " + ", ".join(f"{f}.md {d} ({t})" for f, d, t in missing[:6]))
        if not any(t == "Partnership" for f, d, t in want):
            errs.append("the snapshot holds no Partnership row with an empty cell; the company-event case is not met")
        elif any(t == "Partnership" for f, d, t in missing):
            errs.append("a Partnership row with an empty cell gets no TO GRADE line")
        if code != 0:
            errs.append(f"check-data exits {code}; a TO GRADE line never changes the exit code (0 on this folder "
                        "before the build)")
        print(f"{len(want)} row(s) with an empty Talk/Implement cell in {len({f for f, _, _ in want})} profile(s); "
              f"{len(lines)} TO GRADE line(s) printed; exit {code}.")
        if errs:
            print("FAIL\n- " + "\n- ".join(errs))
            return 1
        print("PASS")
        return 0
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
