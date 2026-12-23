"""C4: every check rule has a committed fault sample that must fail, and each
script has a clean sample that must pass; the job fails if either behaves
otherwise.

Files: for each of check-refs, check-templates, check-words, check-data and
check-messages, tests/checks/<script>/fail/ has case folders, each with a
non-empty expect.txt, and pass/ has at least one case folder. A rule counts as
covered only when a fail case for it, run through main's script, exits 1 and
its expect.txt text sits in a problem line that names the rule: a FAIL line
for check-messages, and never a line the script also prints on a clean pass
case (check-messages prints its manual judgment checklist, which names M6 and
M15 among others, on every run; that does not count). Only count-check rules
are required.
Behaviour (runner, all planted in pr/):
- a fail case whose content is swapped for a clean case's content -> red;
- a pass case whose content is swapped for a fail case's content -> red;
- a fail case whose expect.txt names text the script never prints -> red;
- all fail cases of a script removed -> red;
- for each rule, all fail cases that cover it removed -> red;
- all pass cases of a script removed -> red.
"""
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# Every rule each script reports as a count check, as the words of its own
# failure message. check-messages also prints a manual JUDGMENT checklist on
# every run (M3, M5, M6, M7, M10, M12, M14, M15, M16, M17 appear there); those
# lines never count. Only its count-check rules are required here:
# M1, M2, M4, M6, M8, M9, M11, M13, M15 (the fails.append(...) lines).
RULES = {
    "check-words": [r"'move' for what a competitor does", r"threat before Talk or Implement"],
    "check-refs": [r"does not exist", r"is in \S+, not \S+", r"retired wording", r"DUPLICATE section"],
    "check-templates": [r"DUPLICATE block"],
    "check-data": [r"MISSING", r"MISSHAPED"],
    "check-messages": [r"\bM1\b", r"\bM2\b", r"\bM4\b", r"\bM6\b", r"\bM8\b", r"\bM9\b",
                       r"\bM11\b", r"\bM13\b", r"\bM15\b"],
}


def invoke(root, script, case):
    """Run main's script on one case folder, the way the interface describes:
    repo-root scripts on the folder, check-data on the folder with the
    contract, check-messages on the capture files in the folder."""
    exe = os.path.join(root, "scripts", script + ".py")
    if script == "check-data":
        contract = os.path.join(case, "data-contract.md")
        if not os.path.isfile(contract):
            contract = os.path.join(root, "docs", "data-contract.md")
        args = [case, "--contract", contract]
    elif script == "check-messages":
        args = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(case) for f in fs
                      if f.endswith(".md") and f.lower() != "readme.md")
        h.need(args, f"{os.path.relpath(case, root)} holds no capture (.md) file")
    else:
        args = [case]
    try:
        p = subprocess.run([sys.executable, exe] + args, capture_output=True, text=True,
                           timeout=120, cwd=root)
    except subprocess.TimeoutExpired:
        raise h.Fail(f"{script} timed out on {os.path.relpath(case, root)}")
    return p.returncode, p.stdout + p.stderr


def covered_rules(root, script, rules):
    """{rule: [case, ...]} for the fail cases that really report the rule:
    the script exits 1, the output holds the expect.txt text, and a line that
    holds it is a problem line (FAIL for check-messages; never a line the
    script also prints on a clean pass case, such as the judgment checklist)
    that matches the rule."""
    passes = h.cases(root, script, "pass")
    code, clean = invoke(root, script, passes[0])
    h.need(code == 0, f"{script}: pass case {os.path.basename(passes[0])} does not exit 0 (got {code}):\n{h.tail(clean, 10)}")
    every_run = {l.strip() for l in clean.splitlines() if l.strip()}
    cov = {r: [] for r in rules}
    for c in h.cases(root, script, "fail"):
        exp = (h.expect_text(c) or "").strip()
        code, out = invoke(root, script, c)
        rel = os.path.relpath(c, root)
        h.need(code == 1, f"{rel}: {script} exits {code}, not 1:\n{h.tail(out, 10)}")
        h.need(exp in out, f"{rel}: output does not contain expect.txt ({exp[:80]!r}):\n{h.tail(out, 10)}")
        exp_lines = [e.strip() for e in exp.splitlines() if e.strip()]
        hit = [l.strip() for l in out.splitlines() if any(e in l for e in exp_lines)]
        problem = [l for l in hit if l not in every_run and not l.startswith("[ ]")
                   and (script != "check-messages" or "FAIL" in l)]
        for r in rules:
            if any(re.search(r, l) for l in problem):
                cov[r].append(c)
    return cov


def files_check(root):
    covers = {}
    for script, rules in RULES.items():
        fails = h.cases(root, script, "fail")
        passes = h.cases(root, script, "pass")
        h.need(fails, f"tests/checks/{script}/fail/ has no case folder")
        h.need(passes, f"tests/checks/{script}/pass/ has no case folder")
        for c in fails:
            t = h.expect_text(c)
            h.need(t is not None and t.strip(), f"{os.path.relpath(c, root)} has no non-empty expect.txt")
        cov = covered_rules(root, script, rules)
        for rule in rules:
            h.need(cov[rule], f"{script}: no fail case makes the script exit 1 with expect.txt text in a "
                              f"problem line for the rule /{rule}/ (the judgment checklist does not count)")
        covers[script] = cov
    return covers


def behaviour(root, covers):
    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        for script, rules in RULES.items():
            fails = h.cases(pr, script, "fail")
            passes = h.cases(pr, script, "pass")

            h.replace_contents(fails[0], passes[0])
            h.assert_red(tmp, f"{script}: fail case {os.path.basename(fails[0])} made clean")
            h.reset_pr(tmp, root)

            h.replace_contents(passes[0], fails[0])
            h.assert_red(tmp, f"{script}: pass case {os.path.basename(passes[0])} given a fault")
            h.reset_pr(tmp, root)

            h.write(os.path.join(fails[0], "expect.txt"), "ZZ text no check ever prints QX7\n")
            h.assert_red(tmp, f"{script}: fail case expect.txt names text the script never prints")
            h.reset_pr(tmp, root)

            shutil.rmtree(os.path.join(pr, "tests", "checks", script, "fail"))
            h.assert_red(tmp, f"{script}: every fail case removed")
            h.reset_pr(tmp, root)

            for rule in rules:
                rel = {os.path.relpath(c, root) for c in covers[script][rule]}
                gone = [c for c in fails if os.path.relpath(c, pr) in rel]
                if len(gone) == len(fails):
                    continue  # same as removing all, already checked
                for c in gone:
                    shutil.rmtree(c)
                h.assert_red(tmp, f"{script}: the fail case(s) for rule /{rule}/ removed "
                                  f"({', '.join(os.path.basename(c) for c in gone)})")
                h.reset_pr(tmp, root)

            shutil.rmtree(os.path.join(pr, "tests", "checks", script, "pass"))
            h.assert_red(tmp, f"{script}: every pass case removed")
            h.reset_pr(tmp, root)
    finally:
        h.cleanup(tmp)


def run(root):
    covers = files_check(root)
    behaviour(root, covers)


if __name__ == "__main__":
    h.main(run)
