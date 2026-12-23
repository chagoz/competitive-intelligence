"""C8 (part b): the planted faults are committed and checked on every PR.

In the PR folder:
- tests/checks/kit-check/pass/clean exists and holds at least 3 runs;
- for each rule (missing-section, missing-field, score-out-of-range,
  picks-too-different) a case tests/checks/kit-check/fail/<rule> exists with
  an expect.txt that names the rule;
- by the tests' own reading of the stricter contract (harness.reference,
  with the PR's pass bar), pass/clean breaks no rule and each fail/<rule>
  breaks its rule;
- kit-check run directly on them, with the PR's pass bar: pass/clean passes
  (exit 0, 'Result: pass') and each fail/<rule> exits 1 with a
  'FAIL <rule>' line;
- scripts/run-checks.py, run as on a PR on a temp copy
  (--base <copy> --pr <copy>), is green and prints a
  'PASS self-test kit-check' line;
- with the fail case of one rule removed from the copy, the same run is red
  with a 'FAIL self-test kit-check' line: the runner keeps kit-check's rule
  list, so a case cannot be dropped unnoticed;
- with the pass case given a fault (one run's result.json not JSON), the
  run is red with 'FAIL self-test kit-check'.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CASES = os.path.join("tests", "checks", "kit-check")


def runner(copy):
    script = os.path.join(copy, "scripts", "run-checks.py")
    h.need(os.path.isfile(script), "scripts/run-checks.py not found")
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON") and k not in ("GITHUB_TOKEN", "GH_TOKEN")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script, "--base", copy, "--pr", copy],
                           cwd=copy, capture_output=True, text=True, timeout=55, env=env)
    except subprocess.TimeoutExpired:
        raise h.Fail("run-checks.py timed out")
    return p.returncode, p.stdout + p.stderr


def line(out, word):
    return [l.strip() for l in out.splitlines() if re.match(rf"^{word} self-test kit-check\b", l.strip())]


def run(root):
    cases = os.path.join(root, CASES)
    clean = os.path.join(cases, "pass", "clean")
    h.need(os.path.isdir(clean), f"{CASES}/pass/clean is missing")
    runs = [d for d in os.listdir(clean) if re.fullmatch(r"run-\d+", d) and os.path.isdir(os.path.join(clean, d))]
    h.need(len(runs) >= 3, f"{CASES}/pass/clean holds {len(runs)} run(s), a set needs at least 3")
    for rule in h.RULES:
        case = os.path.join(cases, "fail", rule)
        h.need(os.path.isdir(case), f"{CASES}/fail/{rule} is missing")
        exp = os.path.join(case, "expect.txt")
        h.need(os.path.isfile(exp), f"{CASES}/fail/{rule}/expect.txt is missing")
        h.need(rule in h.read(exp), f"{CASES}/fail/{rule}/expect.txt does not name the rule '{rule}'")

    bar_path = h.pass_bar_path(root)
    bar = h.Bar(bar_path)
    h.need(not h.reference(bar, clean),
           f"{CASES}/pass/clean breaks the stricter contract: {h.reference(bar, clean)[:4]}")
    for rule in h.RULES:
        case = os.path.join(cases, "fail", rule)
        probs = h.reference(bar, case)
        h.need(any(p[0] == rule for p in probs),
               f"{CASES}/fail/{rule} does not break {rule} by the contract; it breaks {probs[:4]}")
    kit = h.Kit(root)
    try:
        kit.passes(f"{CASES}/pass/clean", clean, bar_path)
        for rule in h.RULES:
            code, out = kit.run(f"{CASES}/fail/{rule}", os.path.join(cases, "fail", rule), bar_path)
            h.need(code == 1 and any(l.startswith(f"FAIL {rule}") for l in h.fail_lines(out)),
                   f"{CASES}/fail/{rule}: expected exit 1 with 'FAIL {rule}', got {code}\n{h.tail(out)}")
    finally:
        kit.close()

    tmp = tempfile.mkdtemp(prefix="test-kit-runner-")
    try:
        copy = h.copy_repo(root, os.path.join(tmp, "repo"))
        code, out = runner(copy)
        h.need(code == 0, f"run-checks.py on an unchanged copy exits {code}, not 0\n{h.tail(out)}")
        h.need(line(out, "PASS"), f"no 'PASS self-test kit-check' line\n{h.tail(out)}")

        shutil.rmtree(os.path.join(copy, CASES, "fail", "score-out-of-range"))
        code, out = runner(copy)
        h.need(code == 1 and line(out, "FAIL"),
               f"with fail/score-out-of-range removed, expected red with 'FAIL self-test kit-check', got exit {code}\n{h.tail(out)}")

        shutil.rmtree(copy)
        copy = h.copy_repo(root, os.path.join(tmp, "repo"))
        pc = os.path.join(copy, CASES, "pass", "clean")
        first = sorted(d for d in os.listdir(pc) if re.fullmatch(r"run-\d+", d))[0]
        h.write(os.path.join(pc, first, "result.json"), "{ not json, invented\n")
        code, out = runner(copy)
        h.need(code == 1 and line(out, "FAIL"),
               f"with the pass case broken, expected red with 'FAIL self-test kit-check', got exit {code}\n{h.tail(out)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    h.main(run)
