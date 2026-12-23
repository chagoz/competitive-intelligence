"""C12: a kit-only criterion is marked in the ticket's test folder and listed
as left to the kit, never passed silently.

Behaviour (runner with --ticket, planted ticket in base/):
- criteria C1 (tested, passes), C2 [kit], C3 [kit] -> green, and the output
  has a 'KIT C2' line and a 'KIT C3' line, and no 'PASS' line for C2 or C3;
- the same with no [kit] mark on C2 (and still no test) -> red;
- a ticket whose only criterion is [kit] -> 'KIT C1' printed, no PASS for C1.
Files: in this ticket's criteria.md, every [kit] line ends with '[kit]'
and a [kit] criterion has no test file (it cannot be both).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-planted-ticket"


def kit_lines(out):
    return [l.strip() for l in out.splitlines() if l.strip().startswith("KIT ")]


def run(root):
    d = os.path.join(root, "tests", "tickets", "checks-on-every-pr")
    crit = os.path.join(d, "criteria.md")
    h.need(os.path.isfile(crit), "tests/tickets/checks-on-every-pr/criteria.md not found")
    files = os.listdir(d)
    for c, text, kit in h.read_criteria(crit):
        h.need(not ("[kit]" in text and not kit), f"{c}: '[kit]' must end the line")
        if kit:
            h.need(not any(re.fullmatch(rf"test_{c}(_\w+)?\.py", f) for f in files),
                   f"{c} is marked [kit] but also has a test file")

    tmp = h.baseline(root)
    try:
        base = os.path.join(tmp, "base")
        crits = ["C1: tested", "C2: judged by the kit [kit]", "C3: also judged by the kit [kit]"]
        h.plant_ticket(base, SLUG, crits, {"test_C1.py": h.PASS_TEST})
        out = h.assert_green(tmp, "ticket with two kit criteria", "--ticket", SLUG)
        kl = kit_lines(out)
        for c in ("C2", "C3"):
            h.need(any(re.match(rf"^KIT {c}\b", l) for l in kl), f"no 'KIT {c}' line; KIT lines: {kl}")
            h.need(not any(re.search(rf"\b{c}\b", l) for l in h.pass_lines(out)),
                   f"kit criterion {c} is reported as PASS: {h.pass_lines(out)}")
        h.need(not any(re.match(r"^KIT C1\b", l) for l in kl), "tested criterion C1 is listed as KIT")

        h.plant_ticket(base, SLUG, ["C1: tested", "C2: not marked, no test"], {"test_C1.py": h.PASS_TEST})
        h.assert_red(tmp, "C2 has neither a test nor a [kit] mark", "--ticket", SLUG)

        h.plant_ticket(base, SLUG, ["C1: only the kit can judge this [kit]"], {})
        code, out = h.run_checks(tmp, "--ticket", SLUG)
        h.need(any(re.match(r"^KIT C1\b", l) for l in kit_lines(out)), f"kit-only ticket: no 'KIT C1' line\n{h.tail(out)}")
        h.need(not any(re.search(r"\bC1\b", l) for l in h.pass_lines(out)), "kit-only ticket: C1 reported as PASS")
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
