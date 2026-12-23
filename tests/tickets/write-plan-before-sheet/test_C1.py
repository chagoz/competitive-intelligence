"""C1: a run whose write plan was not saved shows no pick list.

Runs <pr_root>/skills/weekly-digest/digest_check.py in sheet mode on an
invented, well-formed sheet and invented run records, all written to a temp
folder (invented names only):
- without --record, the well-formed sheet still passes (exit 0) and a sheet
  with no Details line still fails, as before;
- with --record, a record whose Log has every "Write plan line:" bullet
  ending "Result: written" or "Result: failed, [reason]" and a matching
  "- Write plan ran: [n] written, [m] failed." passes (exit 0), and so does a
  record with no plan line and "- Write plan ran: 0 written, 0 failed.";
- with --record, the same sheet fails (non-zero exit, an error line starting
  "- " that mentions "write plan") when the record has no "Write plan ran:"
  bullet, a line "Result: deferred to the write pass", "Result: pending", a
  line with no Result, "Result: failed" with no reason, or counts in
  "Write plan ran:" that do not match the line bullets;
- the ```python block under SKILL.md's "## Check script" equals
  digest_check.py line by line (trailing whitespace and trailing blank lines
  ignored).
Exit 0 pass, 1 fail.
"""
import difflib
import os
import re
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


def sheet(details=True):
    parts = [
        "**🎯 Pick three signals to lead digest #12.**",
        "4 signals found, 1 December to 7 December. Good run.",
        "",
        candidate("A", "Example Co launched an invented billing tool", "https://example.com/a"),
        "---",
        "",
        candidate("B", "Northwind Ledger opened an invented office", "https://example.org/b"),
        "---",
        "",
        candidate("C", "Sample Ltd shipped an invented report", "https://example.net/c"),
        "---",
        "",
        candidate("D", "Example Co hired an invented lead", "https://example.com/d"),
        "**Which three lead the digest?**",
    ]
    if details:
        parts += ["", "Details: reply details for the full readout."]
    return "\n".join(parts) + "\n"


L_SIGNAL = "- Write plan line: Northwind Ledger profile, Signal history, new row dated 3 December, Signal, 🔴 High 4/5. "
L_REGISTRY = "- Write plan line: Evidence Registry, Example Co newsroom, Last checked 8 December. "
L_LOOKBACK = "- Write plan line: Evidence Registry, Identity look-back row for Sample Ltd, dated 8 December, no change found. "


def record(log):
    return ("Run: weekly-12, 2026-12-08. Window: 1 December to 7 December.\n\n"
            "Progress\n- Topics read: invented billing topic.\n- Companies read: Example Co, Northwind Ledger, Sample Ltd.\n\n"
            "Quiet market: no\n\n"
            "Read: 6 sources across 3 companies, 0 could not be read\n\n"
            "Log\n- Read competitor-list.md, v3.\n- Research pass started 08:00, ended 08:40.\n"
            + "\n".join(log) + "\n")


GOOD = record([
    L_SIGNAL + "Result: written",
    L_REGISTRY + "Result: written",
    L_LOOKBACK + "Result: failed, the registry file was locked by another run",
    "- Write plan ran: 2 written, 1 failed.",
])
ZERO = record(["- Write plan ran: 0 written, 0 failed."])
BAD = {
    "no 'Write plan ran:' bullet": record([
        L_SIGNAL + "Result: written",
        L_REGISTRY + "Result: written",
    ]),
    "a line deferred to the write pass": record([
        L_SIGNAL + "Result: deferred to the write pass",
        L_REGISTRY + "Result: written",
        "- Write plan ran: 1 written, 0 failed.",
    ]),
    "a line pending": record([
        L_SIGNAL + "Result: written",
        L_REGISTRY + "Result: pending",
        "- Write plan ran: 1 written, 0 failed.",
    ]),
    "a line with no Result": record([
        L_SIGNAL + "Result: written",
        L_LOOKBACK.rstrip(),
        "- Write plan ran: 1 written, 0 failed.",
    ]),
    "failed with no reason": record([
        L_SIGNAL + "Result: written",
        L_REGISTRY + "Result: failed",
        "- Write plan ran: 1 written, 1 failed.",
    ]),
    "failed with an empty reason": record([
        L_SIGNAL + "Result: written",
        L_REGISTRY + "Result: failed, ",
        "- Write plan ran: 1 written, 1 failed.",
    ]),
    "counts that do not match": record([
        L_SIGNAL + "Result: written",
        L_REGISTRY + "Result: written",
        L_LOOKBACK + "Result: failed, the registry file was locked by another run",
        "- Write plan ran: 3 written, 0 failed.",
    ]),
    "the 15 December incident: plan deferred, never run": record([
        "- Write plan deferred to the write pass: Evidence Registry Last checked, Northwind Ledger Signal history, Identity look-back rows.",
    ]),
}


def write(tmp, name, text):
    path = os.path.join(tmp, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def run(script, tmp, args):
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script] + args,
                           capture_output=True, text=True, timeout=20, cwd=tmp)
    except subprocess.TimeoutExpired:
        return None, "timeout"
    return p.returncode, p.stdout + p.stderr


def norm(s):
    lines = [l.rstrip() for l in s.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def main():
    if len(sys.argv) != 2:
        print("usage: test_C1.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    d = os.path.join(root, "skills", "weekly-digest")
    script = os.path.join(d, "digest_check.py")
    if not os.path.isfile(script):
        print(f"FAIL: no {script}")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        good_sheet = write(tmp, "sheet.md", sheet())
        code, out = run(script, tmp, ["sheet", good_sheet])
        if code != 0:
            errors.append(f"without --record, the well-formed sheet should pass as before, got exit {code}:\n{out}")
        code, out = run(script, tmp, ["sheet", write(tmp, "nodetails.md", sheet(details=False))])
        if code == 0 or code is None:
            errors.append(f"without --record, a sheet with no Details line should still fail, got exit {code}")
        for name, text in [("good-record.md", GOOD), ("zero-record.md", ZERO)]:
            code, out = run(script, tmp, ["sheet", good_sheet, "--record", write(tmp, name, text)])
            if code != 0:
                errors.append(f"sheet --record {name} should pass, got exit {code}:\n{out.strip()}")
        for n, (label, text) in enumerate(BAD.items(), 1):
            code, out = run(script, tmp, ["sheet", good_sheet, "--record", write(tmp, f"bad{n}.md", text)])
            if code == 0 or code is None:
                errors.append(f"sheet --record with {label} should fail, got exit {code}")
                continue
            msgs = [l for l in out.splitlines() if l.startswith("- ")]
            if not any("write plan" in l.lower() for l in msgs):
                errors.append(f"sheet --record with {label} failed without an error line about the write plan:\n{out.strip()}")
    try:
        skill = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
        m = re.search(r"(?ms)^## Check script\s*\n.*?^```python[ \t]*\n(.*?)^```[ \t]*$", skill)
        if not m:
            errors.append("SKILL.md has no ```python block under '## Check script'")
        else:
            a, b = norm(m.group(1)), norm(open(script, encoding="utf-8").read())
            if a != b:
                diff = list(difflib.unified_diff(a, b, "SKILL.md copy", "digest_check.py", n=0, lineterm=""))
                errors.append("the script embedded in SKILL.md differs from digest_check.py:\n" + "\n".join(diff[:20]))
    except OSError as e:
        errors.append(f"cannot read SKILL.md: {e}")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
