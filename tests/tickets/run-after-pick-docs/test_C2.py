"""C2: the scheduling step (docs/setup-guide.md, "Cadence and scheduling")
names the setting that lets the task run without approval.

On 15 Dec 2026 a scheduled weekly digest ran in auto permission mode and no
approval prompt reached anyone. On 2.24.0 the step only says "check that
each one can run without asking for approval", naming no setting.

Asserts:
 1. docs/setup-guide.md has a "Cadence and scheduling" passage (a heading
    or a bold lead); its region runs to the next heading or rule (---);
 2. the region still tells you to create the scheduled tasks (schedul);
 3. the region names the setting: auto permission mode, in any of the
    forms "auto mode", "Auto permission(s)", "auto-approve / auto-accept",
    "permission mode" followed within a few words by "auto", "Permissions:
    Auto", or "Auto" a few words before "permission(s)" ("Choose Auto
    under Permissions"). It is negated only by not, never, n't or no in
    the two words just before "auto"; "without" does not negate it ("run
    without approval in auto permission mode" names the setting).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

GUIDE = "docs/setup-guide.md"
START = re.compile(r"cadence and scheduling", re.I)
SETTING = re.compile(r"\bauto\b\W{0,3}(permissions?|mode)\b"
                     r"|\bauto[- ]?(approv|accept)\w*"
                     r"|\bpermissions?\W{0,3}mode\b.{0,80}?\bauto\b"
                     r"|\bpermissions?\b.{0,40}?\bto\W{0,3}auto\b"
                     r"|\bpermissions?\W{0,3}auto\b"
                     r"|\bauto\b.{0,20}?\bpermissions?\b", re.I | re.S)
AUTO_NEG = re.compile(r"\bnot\b|n['’]t\b|\bnever\b|\bno\b")


def auto_negated(low, m):
    """Only not / never / n't / no in the two words just before "auto"."""
    a = re.search(r"\bauto", low[m.start():m.end()])
    start = m.start() + (a.start() if a else 0)
    before = re.split(r"[,;:.()\[\]|]", low[:start])[-1]
    return bool(AUTO_NEG.search(" ".join(before.split()[-2:])))


def region(text):
    m = START.search(text)
    if not m:
        return None
    rest = text[m.end():]
    end = re.search(r"^\s*(#+\s|-{3,}\s*$)", rest, re.M)
    return h.flat(text[m.start():m.end() + (end.start() if end else len(rest))])


def run():
    text = h.read(GUIDE)
    reg = region(text)
    if reg is None:
        return [f"{GUIDE}: no 'Cadence and scheduling' passage"]
    problems = []
    if not re.search(r"\bschedul", reg[len("cadence and scheduling"):], re.I):
        problems.append(f"{GUIDE}: the Cadence and scheduling step no longer says to create the scheduled tasks")
    low = reg.lower()
    if not any(not auto_negated(low, m) for m in SETTING.finditer(low)):
        problems.append(f"{GUIDE}: the Cadence and scheduling step does not name the setting that lets a "
                        f"scheduled task run without approval (auto permission mode). Step: {reg[:400]}")
    return problems


if __name__ == "__main__":
    h.finish(run)
