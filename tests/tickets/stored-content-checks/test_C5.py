"""C5: old-form content is never failed by the new checks. On an old-form
profile and on old editions, scripts/check-data.py exits with the same code
and prints the same problem lines as main's script does today, so a
scheduled run on old data does not newly stop.

Main's script is the copy taken when this test was written:
fixtures/main/check-data.py, run with its contract fixtures/main/
data-contract.txt (main at 6f26745). The pull request's script runs with the
pull request's contract.

Fixtures (invented): fixtures/data/old-profile.md (Claimwise: Tier and Tier
rationale keys with the value Tier 1 · Direct, a five-column Signal history
with Grade, a prose Reality check item with no part lines, "🟡 Medium 3/5" in
its text, a closing "Tamsin Vell x Claude" signature line);
fixtures/data/old-edition.md stored as outputs/weekly/2026-11-23-weekly-1.md
and fixtures/data/old-flash.md as outputs/flash/2026-11-20-flash.md (both
before 2026-12-10, both holding Prepared by, Medium and a signature line).
1. Main's script on this folder exits 0 (precondition, checked here).
2. The pull request's script exits with the same code, and its MISSHAPED,
   MISSING, STOP and RENAME lines and '- ' detail lines are the same lines,
   in the same order. It prints no TO FIX line: old content has nothing to
   fix.
3. Upgraded the way the template says (New columns on an old table): the
   same folder with fixtures/data/upgraded-profile.md in place of the old
   profile (Claimwise, its table widened to nine columns with Grade kept,
   one complete new row 2026-12-03 added, empty new cells on the old rows,
   a "Last scan: ... Tamsin Vell x Claude" footer and "🟡 Medium 3/5" in its
   old lines still there). The profile now counts as new-form, and the
   pull request's script exits with the same code as on the folder before
   the upgrade (step 2), and no MISSHAPED, '- ' or TO FIX line names
   claimwise.
4. Guard, so the comparison is not met by a script with no new checks: the
   same folder plus the new-form profile fixtures/data/new-profile.md with a
   new Signal history row with an empty Read cell (2026-12-10) exits 0 (a
   fault in new content changes no exit code) and prints a TO FIX line
   naming sorrel, that row and Read, while no MISSHAPED, '- ' or TO FIX line
   names claimwise or an old edition.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FILES = {
    "profiles/claimwise.md": h.fixture("old-profile.md"),
    "outputs/weekly/2026-11-23-weekly-1.md": h.fixture("old-edition.md"),
    "outputs/flash/2026-11-20-flash.md": h.fixture("old-flash.md"),
}
ROW = ("| 2026-12-10 | Signal | They added vault exports | 🔧 Implement | 🟡 Moderate 3/5 | "
       "`Self-declared` `✅ Confirmed` release notes | | | Vault exports added |")


def run(root, scratch):
    errors = []
    data = h.data_folder(scratch, FILES)
    mcode, mout = h.check_data(root, data, h.MAIN_SCRIPT, h.MAIN_CONTRACT)
    if mcode != 0:
        raise h.Fail(f"main's script exits {mcode} on the old-form fixture; the fixture is wrong:\n" + h.short(mout))
    code, out = h.check_data(root, data)
    if code != mcode:
        errors.append(f"check-data.py exits {code} on old-form data where main's script exits {mcode}:\n" + h.short(out))
    mine, theirs = h.problem_lines(out), h.problem_lines(mout)
    if mine != theirs:
        errors.append("check-data.py prints other problem lines than main's script on old-form data.\nmain:\n  "
                      + "\n  ".join(theirs) + "\nthis pull request:\n  " + "\n  ".join(mine))
    if h.to_fix_lines(out):
        errors.append("check-data.py prints a TO FIX line on old-form data: " + h.to_fix_lines(out)[0])

    before = code
    up = dict(FILES)
    up["profiles/claimwise.md"] = h.fixture("upgraded-profile.md")
    code, out = h.check_data(root, h.data_folder(scratch, up))
    if code != before:
        errors.append(f"check-data.py exits {code} on an old-form profile upgraded the way the template says (table "
                      f"widened, one complete new row, old signature line kept), where it exits {before} before the "
                      "upgrade: the run would stop on an old line:\n" + h.short(out, 500))
    bad = [l.strip() for l in (out or "").splitlines()
           if "claimwise" in l.lower() and l.strip().startswith(("-", "MISSHAPED", h.LABEL))]
    if bad:
        errors.append("an upgraded old-form profile is reported: " + bad[0])

    files = dict(FILES)
    files["profiles/sorrel.md"] = h.add_row(h.fixture("new-profile.md"), ROW)
    code, out = h.check_data(root, h.data_folder(scratch, files))
    if code != 0 or not h.to_fix(out, "sorrel", "2026-12-10", "Read"):
        errors.append(f"guard: with a new-form profile holding a new row with no Read date beside the old data, "
                      f"check-data.py exits {code} (TO FIX line: {h.to_fix(out, 'sorrel', '2026-12-10', 'Read')}); it must exit 0 and "
                      "print a TO FIX line naming sorrel, the row "
                      "2026-12-10 and Read, so the new checks are in place:\n" + h.short(out, 400))
    for name in ("claimwise", "2026-11-23-weekly-1", "2026-11-20-flash"):
        bad = [l for l in out.splitlines() if name in l.lower() and l.strip().startswith(("-", "MISSHAPED", h.LABEL))]
        if bad:
            errors.append(f"guard: old-form {name} is reported: " + bad[0].strip())
    return errors


if __name__ == "__main__":
    h.main(run)
