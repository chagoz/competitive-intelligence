"""C2: the write pass checks the run record before the result message.

Runs <pr_root>/skills/weekly-digest/digest_check.py in its new record mode,
`digest_check.py record <run record file>`, on invented run records written
to a temp folder (invented names only):
- a record whose Log has every "Write plan line:" bullet ending
  "Result: written" or "Result: failed, [reason]" and a matching
  "- Write plan ran: [n] written, [m] failed." passes (exit 0, prints PASS),
  and so does a record with no plan line and
  "- Write plan ran: 0 written, 0 failed.";
- a record with no "Write plan ran:" bullet, a line
  "Result: deferred to the write pass", "Result: pending", a line with no
  Result, "Result: failed" with no reason, or counts in "Write plan ran:"
  that do not match the line bullets fails with exit 1 and an error line
  starting "- " that mentions "write plan".
Exit 0 pass, 1 fail.
"""
import os
import subprocess
import sys
import tempfile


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


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    script = os.path.join(root, "skills", "weekly-digest", "digest_check.py")
    if not os.path.isfile(script):
        print(f"FAIL: no {script}")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in [("good-record.md", GOOD), ("zero-record.md", ZERO)]:
            code, out = run(script, tmp, ["record", write(tmp, name, text)])
            if code != 0 or "PASS" not in out:
                errors.append(f"record {name} should pass (exit 0, PASS), got exit {code}:\n{out.strip()}")
        for n, (label, text) in enumerate(BAD.items(), 1):
            code, out = run(script, tmp, ["record", write(tmp, f"bad{n}.md", text)])
            if code != 1:
                errors.append(f"record with {label} should fail with exit 1, got exit {code}:\n{out.strip()}")
                continue
            msgs = [l for l in out.splitlines() if l.startswith("- ")]
            if not any("write plan" in l.lower() for l in msgs):
                errors.append(f"record with {label} failed without an error line about the write plan:\n{out.strip()}")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
