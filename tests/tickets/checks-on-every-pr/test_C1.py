"""C1: on every PR to main, check-refs, check-templates and check-words run on
the PR's files, and check-data runs on a committed, invented sample data folder
that passes on main.

Static: the workflow triggers on pull_request_target for main with no path or
type filter that skips PRs, and runs base's run-checks.py on base/ and pr/.
Behaviour: an unchanged copy is green with a PASS line for each of the four
checks; a fault planted in pr/ for each check turns it red with a FAIL line
naming that check; the same fault planted only in base/ leaves it green (the
PR's files are what is checked); the sample passes check-data on its own and
breaking it turns the runner red.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def static(root):
    lines = h.workflow_lines(root)
    ev = h.triggers(lines)
    h.need("pull_request_target" in ev, f"no pull_request_target trigger; triggers: {sorted(ev)}")
    conf = ev["pull_request_target"]
    h.need("main" in h.branches_of(conf), f"pull_request_target is not filtered to branch main: {conf}")
    text = "\n".join(conf)
    h.need(not re.search(r"paths(-ignore)?\s*:|branches-ignore\s*:", text),
           "pull_request_target has a paths/branches-ignore filter, so some PRs to main skip the checks")
    m = re.search(r"types\s*:\s*\[([^\]]*)\]", text)
    if m or re.search(r"types\s*:", text):
        listed = m.group(1) if m else text
        for t in ("opened", "synchronize", "reopened"):
            h.need(t in listed, f"pull_request_target types leave out '{t}'")
    runner = [h.run_text(s) for s in h.steps(lines) if re.search(r"python3?\s+base/scripts/run-checks\.py\b", h.run_text(s))]
    h.need(runner, "no step runs 'python3 base/scripts/run-checks.py'")
    h.need(any(re.search(r"--base[\s=]+['\"]?base\b", r) and re.search(r"--pr[\s=]+['\"]?pr\b", r) for r in runner),
           "the step running base/scripts/run-checks.py does not pass --base base --pr pr")

def behaviour(root):
    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        base = os.path.join(tmp, "base")
        code, out = h.run_checks(tmp)
        passed = " ".join(h.pass_lines(out))
        for name in ("check-refs", "check-templates", "check-words", "check-data"):
            h.need(name in passed, f"baseline green but no 'PASS ...{name}' line; PASS lines: {h.pass_lines(out)}")

        # the committed sample passes check-data with main's script and contract
        sample = os.path.join(pr, "tests", "checks", "check-data", "pass", "sample")
        h.need(os.path.isdir(sample), "tests/checks/check-data/pass/sample is missing")
        p = subprocess.run([sys.executable, os.path.join(base, "scripts", "check-data.py"), sample,
                            "--contract", os.path.join(pr, "docs", "data-contract.md")],
                           capture_output=True, text=True, timeout=h.TIMEOUT)
        h.need(p.returncode == 0, f"check-data on the sample exits {p.returncode}, not 0:\n{h.tail(p.stdout)}")
        prof = os.path.join(sample, "profiles")
        h.need(os.path.isdir(prof) and any(n.endswith(".md") for n in os.listdir(prof)),
               "the sample has no competitor profiles: not a real sample data folder")

        plants = {
            "check-words": lambda t: h.write(os.path.join(t, "docs", "zz-planted.md"), "# Planted\n\n" + h.words_violation()),
            "check-refs": lambda t: h.write(os.path.join(t, "docs", "zz-planted.md"), "# Planted\n\n" + h.refs_violation()),
            "check-templates": lambda t: h.write(
                os.path.join(t, "templates", "zz-planted-copy.md"),
                open(os.path.join(t, "templates", "story-template.md"), encoding="utf-8").read()),
        }
        for name, plant in plants.items():
            plant(pr)
            h.assert_red(tmp, f"{name} fault planted in pr/", mention=name)
            h.reset_pr(tmp, root)
            # same fault only in base/: the PR's files are clean, so green
            plant(base)
            h.assert_green(tmp, f"{name} fault planted only in base/ (pr/ clean)")
            for rel in ("docs/zz-planted.md", "templates/zz-planted-copy.md"):
                if os.path.exists(os.path.join(base, rel)):
                    os.remove(os.path.join(base, rel))

        # break the sample in the PR: check-data must go red
        sample = os.path.join(pr, "tests", "checks", "check-data", "pass", "sample")
        reg = os.path.join(sample, "evidence-registry.csv")
        h.need(os.path.isfile(reg), "the sample has no evidence-registry.csv")
        os.remove(reg)
        h.assert_red(tmp, "evidence-registry.csv removed from the check-data sample in pr/", mention="check-data")
    finally:
        h.cleanup(tmp)


def run(root):
    static(root)
    behaviour(root)


if __name__ == "__main__":
    h.main(run)
