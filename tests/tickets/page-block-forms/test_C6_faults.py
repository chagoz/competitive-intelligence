"""C6 (the automatic check): scripts/check-pages.py fails a page that breaks
any of R1 to R4, and passes a page that holds them.

Fixtures beside the test, fixtures/check-pages/ (invented Groundline pages
built from the kit snippets; this test's copies, not <pr_root>'s):
- clean.html holds every rule: a Stories that built table with the story
  icon on its title and Story column and a .cn story name, a Who owns whom
  compact table under an eyebrow with a .cn name, meta lines in order
  (Talk, High threat 4, story; Implement, Moderate threat 3, New signal), an
  L7 threat summary ("2 High threat", a count, not a level).
- Each other file is clean.html with one fault; its name starts with the
  rule it breaks:
  r1-table-title-label (Who owns whom title as p.lab),
  r2-story-column-no-icon (th Story without #i-story),
  r2-stories-title-no-icon (eyebrow Stories that built without #i-story),
  r3-compact-row-bare-name (compact row name as plain text),
  r3-story-cell-bare-name (story name in a plain span),
  r4-threat-before-talk (threat before Talk in a meta line),
  r4-new-signal-before-threat (a complement before the threat),
  r4-bare-high (a meta part reading only "High"),
  r4-mixed-levels (a bare "High threat" on a page with scored levels),
  r4-level-without-threat-word ("from Low 2 to High 5").
Precondition: this test's own reading of the rules (harness.rule_faults)
finds no fault in clean.html and finds the named rule in each fault file.
Then, run from <pr_root> as `python3 -I -B scripts/check-pages.py <page>`:
clean.html exits 0 and prints no line starting with FAIL; each fault file
exits 1 and prints a line starting with FAIL that names its rule (R1..R4);
clean.html and one fault file together exit 1.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

DIR = os.path.join(h.FIXTURES, "check-pages")


def run(root):
    errors = []
    clean = os.path.join(DIR, "clean.html")
    faults = sorted(f for f in os.listdir(DIR) if re.match(r"r[1-4]-.*\.html$", f))
    if h.rule_faults(h.read_abs(clean), "clean.html"):
        raise h.Fail("fixture clean.html breaks a rule by this test's own reading; the fixture is wrong")
    for f in faults:
        rule = "R" + f[1]
        found = h.rule_faults(h.read_abs(os.path.join(DIR, f)), f)
        if not any(x.startswith(rule + " ") for x in found):
            raise h.Fail(f"fixture {f} does not break {rule} by this test's own reading; the fixture is wrong")

    code, out = h.check_pages(root, [clean])
    if code != 0 or re.search(r"(?m)^FAIL", out or ""):
        errors.append(f"check-pages.py on a page that holds R1 to R4 (fixtures/check-pages/clean.html) "
                      f"exits {code}; it must exit 0 with no FAIL line:\n" + h.short(out, 400))
    for f in faults:
        rule = "R" + f[1]
        code, out = h.check_pages(root, [os.path.join(DIR, f)])
        lines = [l for l in (out or "").splitlines() if l.startswith("FAIL")]
        if code != 1:
            errors.append(f"check-pages.py on {f} exits {code}; it must exit 1 ({rule} broken)")
        if not any(re.search(r"\b" + rule + r"\b", l) for l in lines):
            errors.append(f"check-pages.py on {f} prints no line starting with FAIL that names {rule}:\n" + h.short(out, 300))
    code, out = h.check_pages(root, [clean, os.path.join(DIR, faults[0])])
    if code != 1:
        errors.append(f"check-pages.py on clean.html and {faults[0]} together exits {code}; it must exit 1")
    return errors


if __name__ == "__main__":
    h.main(run)
