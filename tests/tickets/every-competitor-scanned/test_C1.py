"""C1: every listed competitor has a scan line, or no pick list.

Runs <pr_root>/skills/weekly-digest/digest_check.py on an invented,
well-formed sheet, an invented competitor list and invented run records, all
written to a temp folder (invented names only).

The competitor list, laid out as the your-workspace/ template is, lists
seven competitors under its group headings:
  1 · Direct: "Ferrowyn (AI-native)", "Glimmerdane: invoicing for mid-size firms"
  2 · Adjacent: "Haskelby Systems, haskelby.example"
  3 · Partners: "Jorvane - consultancy that resells audits"
  4 · Emerging: "Lumbrisk"
  5 · Alternatives: "Mottlebay Ledger"
  To sort: "Tarnwhistle (Looks close to you)"
Not listed: Pellquist under "### AI-native flag", Ordenvale under
"## Not competitors", Vexmoor under "## Corrections log", and the bullets of
"## What to capture per company".

Each run record holds a valid write plan ("- Write plan ran: 0 written, 0
failed.") and its Scan lines in Progress, one per competitor:
"- Scan: [name]. Looked at: [what]. Found: [what]."

- sheet --record --list, full record (every listed competitor scanned, one
  name in lower case, none for the names that are not listed, and
  "- Scan check: PASS, 7 of 7 listed competitors." in Progress): exit 0.
- the same in record mode with --list: exit 0.
- without --list, a record with no Scan line still passes sheet --record and
  record mode (behaviour unchanged).
- sheet --record --list fails (non-zero exit) with an error line starting
  "- " that holds "scan" (case aside) and the competitor's name when:
  Lumbrisk and Tarnwhistle have no Scan line (both named); Jorvane's Found
  is empty; Jorvane's Looked at is empty; groups 2 to 5 and To sort are
  replaced by "covered by topic and company searches" lines, written bare or
  as a Scan line naming the groups (Haskelby Systems, Jorvane, Lumbrisk,
  Mottlebay Ledger and Tarnwhistle named).
- record mode with --list fails the same way on the two-missing record.
Exit 0 pass, 1 fail.
"""
import os
import subprocess
import sys
import tempfile


def candidate(letter, claim, url):
    return (f"**{letter}. {claim}**\n\n"
            "**Event date:** 3 December *inside the window.*  \n"
            "**Score:** 🔧 Implement · 🔴 High 4/5  \n"
            "**Why it matters:** It moves the market example.  \n"
            "**Why this one:** It gives readers a claim to use this week.  \n"
            f"**Source:** [Self-declared] {url}  \n")


SHEET = "\n".join([
    "**🎯 Pick three signals to lead digest #14.**",
    "4 signals found, 8 December to 14 December. Good run.",
    "",
    candidate("A", "Ferrowyn launched an invented billing tool", "https://example.com/a"),
    "---",
    "",
    candidate("B", "Glimmerdane opened an invented office", "https://example.org/b"),
    "---",
    "",
    candidate("C", "Lumbrisk shipped an invented report", "https://example.net/c"),
    "---",
    "",
    candidate("D", "Tarnwhistle hired an invented lead", "https://example.com/d"),
    "**Which three lead the digest?**",
    "",
    "Details: reply details for the full readout.",
]) + "\n"

LIST = """# Competitor List

*The list of competitors you track, organised by group.*

---

## What to capture per company

- **Name and category**, what they actually sell, in your own words
- **Group rationale**, one line, specific to why this company sits in this group
- **Website**, and the date it was last checked

---

## Your groups

### 1 · Direct competitors

- Ferrowyn (AI-native)
- Glimmerdane: invoicing for mid-size firms

### 2 · Adjacent competitors

- Haskelby Systems, haskelby.example

### 3 · Partners and influencers

- Jorvane - consultancy that resells audits

### 4 · Emerging and niche

- Lumbrisk

### 5 · Alternatives buyers already use

- Mottlebay Ledger

### AI-native flag

- Pellquist

### To sort

*Names you gave at setup and have not placed yet.*

- Tarnwhistle (Looks close to you)

---

## Not competitors

- Ordenvale, 3 November

---

## Corrections log

- Vexmoor was a misspelling of Lumbrisk, 2 October

---

*Example operator x Claude · 1 December*
"""

SCANS = {
    "Ferrowyn": "- Scan: Ferrowyn. Looked at: ferrowyn.example newsroom, two trade press searches. Found: a billing tool launch dated 3 December.",
    "Glimmerdane": "- Scan: glimmerdane. Looked at: glimmerdane.example blog and pricing page. Found: a new office dated 9 December.",
    "Haskelby Systems": "- Scan: Haskelby Systems. Looked at: haskelby.example changelog. Found: nothing dated in the window.",
    "Jorvane": "- Scan: Jorvane. Looked at: jorvane.example news page. Found: nothing dated in the window.",
    "Lumbrisk": "- Scan: Lumbrisk. Looked at: lumbrisk.example and its list of reports. Found: a report dated 11 December.",
    "Mottlebay Ledger": "- Scan: Mottlebay Ledger. Looked at: mottlebay.example release notes. Found: nothing dated in the window.",
    "Tarnwhistle": "- Scan: Tarnwhistle. Looked at: tarnwhistle.example careers and press pages. Found: a hire dated 12 December.",
}


def record(progress):
    return ("Run: weekly-14, 2026-12-15. Window: 8 December to 14 December.\n\n"
            "Progress\n- Topics read: invented billing topic, invented audit topic.\n"
            + "\n".join(progress) + "\n\n"
            "Quiet market: no\n\n"
            "Read: 14 sources across 7 companies, 0 could not be read\n\n"
            "Log\n- Read competitor-list.md, v5.\n- Research pass started 08:00, ended 08:50.\n"
            "- Write plan ran: 0 written, 0 failed.\n")


def scans(skip=(), replace=None):
    replace = replace or {}
    return [replace.get(n, l) for n, l in SCANS.items() if n not in skip]


FULL = record(scans() + ["- Scan check: PASS, 7 of 7 listed competitors."])
NONE = record(["- Companies read: Ferrowyn, Glimmerdane."])
MISSING_TWO = record(scans(skip=("Lumbrisk", "Tarnwhistle")))
REST = ("Haskelby Systems", "Jorvane", "Lumbrisk", "Mottlebay Ledger", "Tarnwhistle")
BAD = [
    ("Lumbrisk and Tarnwhistle with no Scan line", MISSING_TWO, ["Lumbrisk", "Tarnwhistle"]),
    ("an empty Found on Jorvane", record(scans(replace={
        "Jorvane": "- Scan: Jorvane. Looked at: jorvane.example news page. Found: "})), ["Jorvane"]),
    ("an empty Looked at on Jorvane", record(scans(replace={
        "Jorvane": "- Scan: Jorvane. Looked at: . Found: nothing dated in the window."})), ["Jorvane"]),
    ("groups 2 to 5 and To sort summed up as covered by searches", record(
        scans(skip=REST) + ["- Groups 2 to 4: other names covered by topic and company searches.",
                            "- Group 5 and To sort: covered by topic and company searches."]), list(REST)),
    ("a Scan line naming groups, not competitors", record(
        scans(skip=REST) + ["- Scan: Groups 2 to 5 and To sort. Looked at: topic and company searches. "
                            "Found: other names covered by topic and company searches."]), list(REST)),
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


def expect_fail(errors, label, code, out, names):
    if code == 0 or code is None:
        errors.append(f"{label}: should fail, got exit {code}:\n{short(out)}")
        return
    msgs = [l.lower() for l in out.splitlines() if l.startswith("- ")]
    for n in names:
        if not any("scan" in l and n.lower() in l for l in msgs):
            errors.append(f"{label}: no error line starting '- ' that holds 'scan' and names {n}:\n{short(out)}")


def main():
    if len(sys.argv) != 2:
        print("usage: test_C1.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    script = os.path.join(root, "skills", "weekly-digest", "digest_check.py")
    if not os.path.isfile(script):
        print(f"FAIL\n- no {script}")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        sheet = write(tmp, "sheet.txt", SHEET)
        lst = write(tmp, "competitor-list.md", LIST)
        full = write(tmp, "full.md", FULL)
        none = write(tmp, "none.md", NONE)
        for mode_args, label in [(["sheet", sheet, "--record", full, "--list", lst], "sheet --record --list, every competitor scanned"),
                                 (["record", full, "--list", lst], "record --list, every competitor scanned"),
                                 (["sheet", sheet, "--record", none], "sheet --record without --list, no Scan line (unchanged)"),
                                 (["record", none], "record without --list, no Scan line (unchanged)")]:
            code, out = run(script, tmp, mode_args)
            if code != 0:
                errors.append(f"{label}: should pass, got exit {code}:\n{short(out)}")
        for i, (label, text, names) in enumerate(BAD, 1):
            rec = write(tmp, f"bad{i}.md", text)
            code, out = run(script, tmp, ["sheet", sheet, "--record", rec, "--list", lst])
            expect_fail(errors, f"sheet --record --list with {label}", code, out, names)
        rec = write(tmp, "missing-two.md", MISSING_TWO)
        code, out = run(script, tmp, ["record", rec, "--list", lst])
        expect_fail(errors, "record --list with Lumbrisk and Tarnwhistle with no Scan line", code, out,
                    ["Lumbrisk", "Tarnwhistle"])
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
