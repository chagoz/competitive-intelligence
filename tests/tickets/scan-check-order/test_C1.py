"""C1: a passing --scans-only check prints the Scan check line for the record.

Runs <pr_root>/skills/weekly-digest/digest_check.py in record mode with
--list and --scans-only on invented run records and invented competitor
lists, all written to a temp folder (invented names only). The records hold
Scan lines only, no write plan yet, as at Step 5.1.

- Six listed competitors (Brindlecove, "Quillmarsh: payroll for clinics",
  "Sorrelgate Analytics, sorrelgate.example", "Wexhallow - reseller of
  audits", Ylverstone, "Zandrio (Looks close to you)" under To sort; Corvellin
  under AI-native flag and Plinkara under Not competitors are not listed),
  every one scanned: exit 0, and the output holds a line that, trailing
  whitespace aside, is exactly "- Scan check: PASS, 6 of 6 listed competitors."
- Three listed competitors (Brindlecove, Quillmarsh, Zandrio), every one
  scanned: exit 0 and the line "- Scan check: PASS, 3 of 3 listed competitors."
- Six listed, Ylverstone with no Scan line: non-zero exit, and no line
  starting "- Scan check: PASS" in the output.
Exit 0 pass, 1 fail.
"""
import os
import subprocess
import sys
import tempfile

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

LIST3 = """# Competitor List

## Your groups

### 1 · Direct competitors

- Brindlecove
- Quillmarsh: payroll for clinics

### To sort

- Zandrio (Looks close to you)

---

## Not competitors

- Plinkara, 3 November
"""

SCANS = {
    "Brindlecove": "- Scan: Brindlecove. Looked at: brindlecove.example newsroom. Found: a pricing change dated 4 December.",
    "Quillmarsh": "- Scan: Quillmarsh. Looked at: quillmarsh.example blog. Found: nothing dated in the window.",
    "Sorrelgate Analytics": "- Scan: Sorrelgate Analytics. Looked at: sorrelgate.example changelog. Found: nothing dated in the window.",
    "Wexhallow": "- Scan: Wexhallow. Looked at: wexhallow.example news page. Found: a partner page dated 10 December.",
    "Ylverstone": "- Scan: Ylverstone. Looked at: ylverstone.example release notes. Found: nothing dated in the window.",
    "Zandrio": "- Scan: Zandrio. Looked at: zandrio.example press page. Found: a hire dated 12 December.",
}


def record(names):
    return ("Run: weekly-20, 2026-12-22. Window: 15 December to 21 December.\n\n"
            "Progress\n- Topics read: invented payroll topic, invented audit topic.\n"
            + "\n".join(SCANS[n] for n in names) + "\n\n"
            "Log\n- Read competitor-list.md, v3.\n- Research pass started 08:00.\n")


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
        l6 = write(tmp, "competitor-list.md", LIST6)
        l3 = write(tmp, "competitor-list-3.md", LIST3)
        cases = [
            ("six listed, all scanned", write(tmp, "r6.md", record(list(SCANS))), l6, 6),
            ("three listed, all scanned", write(tmp, "r3.md", record(["Brindlecove", "Quillmarsh", "Zandrio"])), l3, 3),
        ]
        for label, rec, lst, n in cases:
            code, out = run(script, tmp, ["record", rec, "--list", lst, "--scans-only"])
            want = f"- Scan check: PASS, {n} of {n} listed competitors."
            if code != 0:
                errors.append(f"record --list --scans-only, {label}: should pass, got exit {code}:\n{short(out)}")
            if not any(l.rstrip() == want for l in out.splitlines()):
                errors.append(f"record --list --scans-only, {label}: no output line '{want}':\n{short(out)}")
        rec = write(tmp, "r5.md", record([k for k in SCANS if k != "Ylverstone"]))
        code, out = run(script, tmp, ["record", rec, "--list", l6, "--scans-only"])
        if code == 0 or code is None:
            errors.append(f"record --list --scans-only, Ylverstone not scanned: should fail, got exit {code}:\n{short(out)}")
        if any(l.startswith("- Scan check: PASS") for l in out.splitlines()):
            errors.append(f"record --list --scans-only, Ylverstone not scanned: prints a Scan check PASS line on a failing check:\n{short(out)}")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
