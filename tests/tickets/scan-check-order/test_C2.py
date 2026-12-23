"""C2: the sheet and record checks need the Scan check line, before the write plan.

Runs <pr_root>/skills/weekly-digest/digest_check.py on an invented, well-formed
sheet, an invented competitor list (six listed competitors: Brindlecove,
Quillmarsh, Sorrelgate Analytics, Wexhallow, Ylverstone, Zandrio; Corvellin
under AI-native flag and Plinkara under Not competitors are not listed) and
invented run records, all in a temp folder (invented names only). Every record
has a Scan line for each listed competitor and a valid write plan: two
"- Write plan line: ... Result: written." lines and "- Write plan ran: 2
written, 0 failed." in its Log.

Pass (exit 0) in both "sheet <sheet> --record <rec> --list <list>" and
"record <rec> --list <list>":
- the line "- Scan check: PASS, 6 of 6 listed competitors." in Progress,
  before the write plan lines;
- the same line in the Log, after "Read competitor-list.md" but before the
  first "- Write plan line:".
Fail (non-zero exit) in both modes, with an error line starting "- " that
holds "scan check", "5.1" and "rebuil" (case aside: run the Step 5.1 check,
then rebuild):
- no Scan check line at all;
- "- Scan check: PASS, 5 of 5 listed competitors." (n differs from 6);
- "- Scan check: PASS, 8 of 8 listed competitors." (n differs from 6);
- "- Scan check: PASS, 5 of 6 listed competitors." (not n of n);
- the 6 of 6 line placed after the first "- Write plan line:" (between the two
  write plan lines);
- the 6 of 6 line placed at the end of the record, after "Write plan ran".
Unchanged: with no --list, "sheet --record" and "record" pass on the record
with no Scan check line; "record --list --scans-only" passes on it too (the
Step 5.1 check is the one that writes the line).
Exit 0 pass, 1 fail.
"""
import os
import subprocess
import sys
import tempfile


def candidate(letter, claim, url):
    return (f"**{letter}. {claim}**\n\n"
            "**Event date:** 16 December *inside the window.*  \n"
            "**Score:** 🔧 Implement · 🔴 High 4/5  \n"
            "**Why it matters:** It moves the market example.  \n"
            "**Why this one:** It gives readers a claim to use this week.  \n"
            f"**Source:** [Self-declared] {url}  \n")


SHEET = "\n".join([
    "**🎯 Pick three signals to lead digest #20.**",
    "4 signals found, 15 December to 21 December.",
    "",
    candidate("A", "Brindlecove changed its invented pricing", "https://example.com/a"),
    "---",
    "",
    candidate("B", "Wexhallow added an invented partner", "https://example.org/b"),
    "---",
    "",
    candidate("C", "Zandrio hired an invented lead", "https://example.net/c"),
    "---",
    "",
    candidate("D", "Quillmarsh opened an invented office", "https://example.com/d"),
    "**Which three lead the digest?**",
    "",
    "Details: reply details for the full readout.",
]) + "\n"

LIST6 = """# Competitor List

*The list of competitors you track, organised by group.*

---

## What to capture per company

- **Name and category**, what they actually sell, in your own words
- **Website**, and the date it was last checked

---

## Your groups

### 1 · Direct competitors

- Brindlecove

### 2 · Adjacent competitors

- Quillmarsh: payroll for clinics

### 3 · Partners and influencers

- Sorrelgate Analytics, sorrelgate.example

### 4 · Emerging and niche

- Wexhallow - reseller of audits

### 5 · Alternatives buyers already use

- Ylverstone

### AI-native flag

- Corvellin

### To sort

- Zandrio (Looks close to you)

---

## Not competitors

- Plinkara, 3 November

---

*Example operator x Claude · 1 December*
"""

SCANS = {
    "Brindlecove": "- Scan: Brindlecove. Looked at: brindlecove.example newsroom. Found: a pricing change dated 4 December.",
    "Quillmarsh": "- Scan: Quillmarsh. Looked at: quillmarsh.example blog. Found: nothing dated in the window.",
    "Sorrelgate Analytics": "- Scan: Sorrelgate Analytics. Looked at: sorrelgate.example changelog. Found: nothing dated in the window.",
    "Wexhallow": "- Scan: Wexhallow. Looked at: wexhallow.example news page. Found: a partner page dated 10 December.",
    "Ylverstone": "- Scan: Ylverstone. Looked at: ylverstone.example release notes. Found: nothing dated in the window.",
    "Zandrio": "- Scan: Zandrio. Looked at: zandrio.example press page. Found: a hire dated 12 December.",
}

GOOD = "- Scan check: PASS, 6 of 6 listed competitors."
WP1 = "- Write plan line: Brindlecove profile, Signal history, new row dated 4 December, Signal, 🔴 High 4/5. Result: written."
WP2 = "- Write plan line: Evidence Registry, Wexhallow news page, Last checked 21 December. Result: written."
RAN = "- Write plan ran: 2 written, 0 failed."


def record(progress_check=None, log=None, tail=None):
    progress = list(SCANS.values()) + ([progress_check] if progress_check else [])
    log = log if log is not None else ["- Read competitor-list.md, v3.", WP1, WP2, RAN]
    return ("Run: weekly-20, 2026-12-22. Window: 15 December to 21 December.\n\n"
            "Progress\n- Topics read: invented payroll topic, invented audit topic.\n"
            + "\n".join(progress) + "\n\n"
            "Quiet market: no\n\n"
            "Read: 12 sources across 6 companies, 0 could not be read\n\n"
            "Log\n" + "\n".join(log) + "\n" + (tail + "\n" if tail else ""))


PASSING = [
    ("the Scan check line in Progress, before the write plan", record(GOOD)),
    ("the Scan check line in the Log, before the first write plan line",
     record(log=["- Read competitor-list.md, v3.", GOOD, WP1, WP2, RAN])),
]
FAILING = [
    ("no Scan check line", record()),
    ("a Scan check line saying 5 of 5", record("- Scan check: PASS, 5 of 5 listed competitors.")),
    ("a Scan check line saying 8 of 8", record("- Scan check: PASS, 8 of 8 listed competitors.")),
    ("a Scan check line saying 5 of 6", record("- Scan check: PASS, 5 of 6 listed competitors.")),
    ("the Scan check line between the write plan lines",
     record(log=["- Read competitor-list.md, v3.", WP1, GOOD, WP2, RAN])),
    ("the Scan check line at the end, after Write plan ran", record(tail=GOOD)),
]


def write(tmp, name, text):
    path = os.path.join(tmp, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def run(script, tmp, args):
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script] + args, capture_output=True,
                           text=True, timeout=30, cwd=tmp, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, p.stdout + p.stderr


def short(out, n=700):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


def expect_fail(errors, label, code, out):
    if code == 0 or code is None:
        errors.append(f"{label}: should fail, got exit {code}:\n{short(out)}")
        return
    msgs = [l.lower() for l in out.splitlines() if l.startswith("- ")]
    if not any("scan check" in l and "5.1" in l and "rebuil" in l for l in msgs):
        errors.append(f"{label}: no error line starting '- ' that holds 'scan check', '5.1' and 'rebuil' "
                      f"(run the Step 5.1 check, then rebuild):\n{short(out)}")


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    script = os.path.join(root, "skills", "weekly-digest", "digest_check.py")
    if not os.path.isfile(script):
        print(f"FAIL\n- no {script}")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        sheet = write(tmp, "sheet.txt", SHEET)
        lst = write(tmp, "competitor-list.md", LIST6)
        for i, (label, text) in enumerate(PASSING, 1):
            rec = write(tmp, f"good{i}.md", text)
            for args, mode in [(["sheet", sheet, "--record", rec, "--list", lst], "sheet --record --list"),
                               (["record", rec, "--list", lst], "record --list")]:
                code, out = run(script, tmp, args)
                if code != 0:
                    errors.append(f"{mode} with {label}: should pass, got exit {code}:\n{short(out)}")
        for i, (label, text) in enumerate(FAILING, 1):
            rec = write(tmp, f"bad{i}.md", text)
            for args, mode in [(["sheet", sheet, "--record", rec, "--list", lst], "sheet --record --list"),
                               (["record", rec, "--list", lst], "record --list")]:
                code, out = run(script, tmp, args)
                expect_fail(errors, f"{mode} with {label}", code, out)
        rec = write(tmp, "nocheck.md", record())
        for args, mode in [(["sheet", sheet, "--record", rec], "sheet --record without --list"),
                           (["record", rec], "record without --list"),
                           (["record", rec, "--list", lst, "--scans-only"], "record --list --scans-only")]:
            code, out = run(script, tmp, args)
            if code != 0:
                errors.append(f"{mode}, no Scan check line (unchanged): should pass, got exit {code}:\n{short(out)}")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
