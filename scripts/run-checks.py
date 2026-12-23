#!/usr/bin/env python3
"""Run every repo check on a pull request, and test the checks themselves.

Usage:
  python3 base/scripts/run-checks.py --base <main copy> --pr <PR copy>
      [--changed <file of changed paths>] [--ticket <slug> | --ticket-missing]
      [--tests-pr]

The checks always come from --base (main's copy) and read the files of --pr,
so a pull request cannot loosen a check to make itself pass. The GitHub
workflow .github/workflows/checks.yml calls this script; docs/checks.md says
what each line means.

Prints one line per check: PASS <name> ..., FAIL <name> ..., or KIT <Cn> for
an acceptance criterion left to the test kit, and INFO lines that never count. Exit 0 only when nothing failed,
1 otherwise. A check that exits 2 ("cannot check") is a failure.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time

# The rules each check reports, as words of its own problem line. Every rule
# needs at least one fail case under tests/checks/<check>/fail/ that makes the
# check exit 1 and print that rule. check-messages: only its count checks; its
# judgment checklist is printed on every run and never counts.
RULES = {
    "check-refs": [r"does not exist", r"is in \S+, not \S+", r"retired wording", r"DUPLICATE section"],
    "check-templates": [r"DUPLICATE block"],
    "check-words": [r"'move' for what a competitor does", r"threat before Talk or Implement"],
    "check-pages": [r"\bR1\b", r"\bR2\b", r"\bR3\b", r"\bR4\b", r"\bR7\b"],
    "check-sizes": [r"not a size the design system names"],
    "check-data": [r"MISSING", r"MISSHAPED"],
    "check-messages": [r"\bM1\b", r"\bM2\b", r"\bM3\b", r"\bM4\b", r"\bM6\b", r"\bM8\b", r"\bM9\b",
                       r"\bM10\b", r"\bM11\b", r"\bM12\b", r"\bM13\b", r"\bM15\b", r"\bM16\b", r"\bM18\b"],
    "kit-check": [r"FAIL missing-section", r"FAIL missing-field", r"FAIL score-out-of-range",
                  r"FAIL picks-too-different"],
}
CHECK_TIMEOUT = 300
TICKET_TEST_TIMEOUT = 3600
CRITERION = re.compile(r"^- (C\d+):\s*(.+)$")
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")

failed = False


def report(ok, name, detail="", output=""):
    global failed
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" {detail}" if detail else ""))
    if not ok:
        failed = True
        for line in output.strip().splitlines()[-15:]:
            print(f"     | {line}")


def clean_env():
    env = dict(os.environ)
    for key in ("GITHUB_TOKEN", "GH_TOKEN"):
        env.pop(key, None)
    return env


def run(cmd, cwd, timeout):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=clean_env())
        return p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        return 2, f"timed out after {timeout}s"


def become_subreaper():
    """On Linux, make this runner adopt every orphan a ticket test leaves
    behind, even one that detached itself with setsid, so it can be stopped."""
    try:
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        return libc.prctl(36, 1, 0, 0, 0) == 0  # PR_SET_CHILD_SUBREAPER
    except (OSError, AttributeError):
        return False


def descendants():
    """Every live process below this runner, read from /proc."""
    me, kids = os.getpid(), {}
    for entry in os.listdir("/proc") if os.path.isdir("/proc") else []:
        if not entry.isdigit():
            continue
        try:
            with open(f"/proc/{entry}/stat", "rb") as fh:
                raw = fh.read()
            ppid = int(raw[raw.rindex(b")") + 2:].split()[1])
        except (OSError, ValueError, IndexError):
            continue
        kids.setdefault(ppid, []).append(int(entry))
    out, todo = [], list(kids.get(me, []))
    while todo:
        pid = todo.pop()
        out.append(pid)
        todo.extend(kids.get(pid, []))
    return out


def stop_descendants():
    """Kill every process below this runner until none is left. Orphans come
    back to the runner as their parents die, so repeat until it is empty."""
    for _ in range(50):
        pids = descendants()
        if not pids:
            return True
        for pid in pids:
            try:
                os.kill(pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                pass
        while True:
            try:
                if os.waitpid(-1, os.WNOHANG)[0] == 0:
                    break
            except ChildProcessError:
                break
        time.sleep(0.05)
    return not descendants()


def run_isolated(cmd, cwd, timeout):
    """Run one ticket test apart from the others. It may run the pull
    request's code: Python starts isolated (-I, no user site or PYTHON*
    variables), with a fresh home and temp folder, in its own process group,
    which is killed when the test ends; stop_descendants then stops anything
    that detached itself, so nothing it started lives on.
    Output goes to a file, not a pipe, so a process left running cannot hold
    the test open."""
    home = tempfile.mkdtemp(prefix="ticket-test-home-")
    env = {k: v for k, v in clean_env().items() if not k.startswith("PYTHON")}
    # -I covers the test itself; this keeps user site-packages off for any
    # Python the test starts in turn.
    # -B and PYTHONDONTWRITEBYTECODE stop Python writing cache files, so any
    # cache file that appears in main's copy is a real change and is caught.
    env.update(HOME=home, TMPDIR=home, PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1")
    log = os.path.join(home, "output.txt")
    full = [cmd[0], "-I", "-B"] + cmd[1:]
    try:
        with open(log, "w") as fh:
            proc = subprocess.Popen(full, cwd=cwd, stdout=fh, stderr=subprocess.STDOUT,
                                    stdin=subprocess.DEVNULL, env=env, start_new_session=True)
        try:
            code = proc.wait(timeout=timeout)
            timed_out = False
        except subprocess.TimeoutExpired:
            code, timed_out = 2, True
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
        proc.wait()
        if not stop_descendants():
            code = 2
            out_note = "\na process the test started could not be stopped"
            stuck = True
        else:
            out_note = ""
            stuck = False
        with open(log, encoding="utf-8", errors="replace") as fh:
            out = fh.read()
        out += out_note
        if timed_out:
            out += f"\ntimed out after {timeout}s"
        return (None if stuck else code), out
    finally:
        shutil.rmtree(home, ignore_errors=True)


def check(base, pr, name, args):
    return run([sys.executable, os.path.join(base, "scripts", name + ".py")] + args, pr, CHECK_TIMEOUT)


def check_args(pr, name, target):
    """How a check is pointed at a repo copy, a data folder or a sample case."""
    if name == "check-data":
        contract = os.path.join(target, "data-contract.md")
        if not os.path.isfile(contract):
            contract = os.path.join(pr, "docs", "data-contract.md")
        return [target, "--contract", contract]
    if name == "kit-check":
        return [target, "--pass-bar", os.path.join(pr, "tests", "kit", "pass-bar.md")]
    if name == "check-messages":
        return sorted(os.path.join(d, f) for d, _, fs in os.walk(target) for f in fs
                      if f.endswith(".md") and f.lower() != "readme.md")
    return [target]


KIT_CODE = ("kit.css", "kit.js", "snippets.html", "icons.html", "fonts.css")


def kit_version(root):
    """The whole number in templates/page-kit/VERSION, or None when it is missing or unreadable."""
    try:
        with open(os.path.join(root, "templates", "page-kit", "VERSION"), encoding="utf-8") as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return None


def kit_upgrades(root):
    """({version: True when it has a step function, False when None}, None) from root's
    templates/page-kit/upgrades.py, or (None, reason) when it cannot be read. The file is the pull
    request's code, so it is loaded the way ticket tests run: isolated, in its own process group, with
    no token in its environment (run_isolated). The answer is the last line it prints."""
    path = os.path.join(root, "templates", "page-kit", "upgrades.py")
    if not os.path.isfile(path):
        return None, "the file is missing"
    code = ("import importlib.util,json,sys;s=importlib.util.spec_from_file_location('u',sys.argv[1]);"
            "m=importlib.util.module_from_spec(s);s.loader.exec_module(m);"
            "print();print(json.dumps({str(k):(v[1] is not None) for k,v in m.UPGRADES.items()}))")
    rc, out = run_isolated([sys.executable, "-c", code, os.path.abspath(path)], root, CHECK_TIMEOUT)
    lines = [l for l in (out or "").splitlines() if l.strip()]
    try:
        if rc != 0:
            raise ValueError
        return {int(k): bool(v) for k, v in json.loads(lines[-1]).items()}, None
    except (ValueError, IndexError, AttributeError, TypeError):
        return None, (lines[-1] if lines else "it printed no steps")


def repo_checks(base, pr, changed):
    for name in ("check-refs", "check-templates", "check-words"):
        code, out = check(base, pr, name, [pr])
        report(code == 0, name, f"on the pull request's files (exit {code})", out)

    # The design system's rules R1 to R4 and R7 (docs/design-system.md, section 3) on every page under docs/.
    # Judged against the pull request's own page kit (only read, never run), so a kit change and the pages it
    # rebuilds land together.
    code, out = check(base, pr, "check-pages", [pr, "--kit", os.path.join(pr, "templates", "page-kit")])
    report(code == 0, "check-pages", f"on every page under docs/ (exit {code})", out)

    # Every text size in the page kit's styles is one docs/design-system.md names (section 2).
    code, out = check(base, pr, "check-sizes", [pr])
    report(code == 0, "check-sizes", f"on the page kit's styles (exit {code})", out)

    # A change to the page kit's code ships with a new kit version, so every page an operator already has
    # is rebuilt in the new kit at the next run (scripts/page-version.py, operating-rules.md section 11).
    kit_files = [f"templates/page-kit/{n}" for n in KIT_CODE] + ["scripts/page-kit.py", "scripts/render-profiles.py"]
    touched = [p for p in changed if p in kit_files]
    vb, vp = kit_version(base), kit_version(pr)
    if vb is not None and (vp is None or vp < vb):
        report(False, "kit-version", f"templates/page-kit/VERSION went down or is missing: {vb} to {vp}")
    elif touched:
        old, new = kit_version(base), kit_version(pr)
        report(new is not None and new > (old or 1), "kit-version",
               f"{', '.join(touched)} changed and VERSION went from {old or 1} to {new}" if new is not None and new > (old or 1)
               else f"page kit changed without a new kit version: {', '.join(touched)} changed, raise templates/page-kit/VERSION")
    else:
        report(True, "kit-version", "page kit code unchanged")

    # Every kit version from 3 has an upgrade step for old pages (templates/page-kit/upgrades.py), and a kit
    # version that changes how a block is built (snippets.html) ships a real step, not None, so an old digest
    # or Stories page refreshed by scripts/refresh-page.py gets the new markup too.
    if vp is not None and vp >= 3:
        steps, err = kit_upgrades(pr)
        before, _ = kit_upgrades(base) if vb is not None and vb >= 3 else ({}, None)
        snippets = "templates/page-kit/snippets.html" in changed and (vb is None or vp > vb)
        missing = [n for n in range(3, vp + 1) if steps is not None and n not in steps]
        dropped = [n for n, real in (before or {}).items() if real and steps is not None and not steps.get(n)]
        if steps is None:
            report(False, "kit-upgrade", f"templates/page-kit/upgrades.py cannot be read: {err}")
        elif missing:
            report(False, "kit-upgrade", f"templates/page-kit/upgrades.py has no step for kit {', '.join(map(str, missing))}")
        elif dropped:
            report(False, "kit-upgrade", f"the upgrade step for kit {', '.join(map(str, dropped))} was removed: old pages "
                                         "would keep the old markup")
        elif snippets and not steps.get(vp):
            report(False, "kit-upgrade", f"snippets.html changed in kit {vp} but its upgrade step is None: "
                                         "add the step that rewrites old pages' blocks to the new markup")
        else:
            report(True, "kit-upgrade", f"an upgrade step for every kit version from 3 to {vp}")

    sample = os.path.join(pr, "tests", "checks", "check-data", "pass", "sample")
    if not os.path.isdir(sample):
        report(False, "check-data", "tests/checks/check-data/pass/sample is missing")
    else:
        code, out = check(base, pr, "check-data", check_args(pr, "check-data", sample))
        report(code == 0, "check-data", f"on the invented sample data folder (exit {code})", out)

    # Every message block written in the skills, templates and rules follows the countable message rules (M10 to M12) and the emoji list.
    code, out = check(base, pr, "check-messages", ["--skills", pr])
    report(code == 0, "check-messages skills", f"on every message block in the skills, templates and rules (exit {code})", out)

    # Every update headline in CHANGELOG.md, which operators read in the Update available line, uses only listed emoji
    # and, from the cutoff in rules/language-guidelines.md, follows U1 to U3.
    code, out = check(base, pr, "check-messages", ["--changelog", pr])
    report(code == 0, "check-messages changelog", f"on every update headline in CHANGELOG.md (exit {code})", out)

    # Every capture that changed, and every capture that names a changed worded message's file (template: <path>,
    # <title> in a message heading), so a changed worded message fails a capture that no longer fits it. Each is
    # checked on its own, its file named on its line; worded messages are read from the pull request's files.
    captures = sorted(set(p for p in changed if p.startswith("tests/captures/") and p.endswith(".md")
                          and os.path.isfile(os.path.join(pr, p))) | set(naming_captures(pr, changed)))
    if not captures:
        report(True, "check-messages: no capture changed and no capture names a changed file")
    for p in captures:
        code, out = check(base, pr, "check-messages", ["--root", pr, os.path.join(pr, p)])
        report(code == 0, "check-messages", f"on {p} (exit {code})", out)


def naming_captures(pr, changed):
    """The captures under tests/captures/ whose message headings name a changed file as their worded message."""
    folder = os.path.join(pr, "tests", "captures")
    wanted = {p.strip() for p in changed}
    out = []
    for d, _, fs in os.walk(folder):
        for f in sorted(fs):
            if not f.endswith(".md"):
                continue
            path = os.path.join(d, f)
            try:
                with open(path, encoding="utf-8") as fh:
                    text = fh.read()
            except (OSError, UnicodeDecodeError):
                continue
            named = re.findall(r"(?m)^(?:#{1,6}\s+Message\b|<!--\s*Message\b).*?\btemplate:\s*([^,\n]+?)\s*,", text)
            # A path written as ./skills/x.md names the same file as skills/x.md.
            if any(os.path.normpath(n.strip()).replace(os.sep, "/") in wanted for n in named):
                out.append(os.path.relpath(path, pr).replace(os.sep, "/"))
    return out


def case_dirs(pr, name, kind):
    d = os.path.join(pr, "tests", "checks", name, kind)
    if not os.path.isdir(d):
        return []
    return sorted(os.path.join(d, c) for c in os.listdir(d) if os.path.isdir(os.path.join(d, c)))


def self_test(base, pr):
    """Each check must fail on its fail cases, for the reason in expect.txt,
    pass on its pass cases, and cover every rule in RULES."""
    for name, rules in RULES.items():
        label = f"self-test {name}"
        fails, passes = case_dirs(pr, name, "fail"), case_dirs(pr, name, "pass")
        if not passes:
            report(False, label, f"tests/checks/{name}/pass/ has no case")
            continue
        if not fails:
            report(False, label, f"tests/checks/{name}/fail/ has no case")
            continue
        every_run = set()
        ok = True
        for i, case in enumerate(passes):
            rel = os.path.relpath(case, pr)
            code, out = check(base, pr, name, check_args(pr, name, case))
            if code != 0:
                report(False, label, f"{rel}: exit {code}, a pass case must exit 0", out)
                ok = False
            elif i == 0:
                every_run = {l.strip() for l in out.splitlines() if l.strip()}
        covered = {r: [] for r in rules}
        for case in fails:
            rel = os.path.relpath(case, pr)
            exp_path = os.path.join(case, "expect.txt")
            expect = open(exp_path, encoding="utf-8").read().strip() if os.path.isfile(exp_path) else ""
            if not expect:
                report(False, label, f"{rel}: no expect.txt saying what it must print")
                ok = False
                continue
            code, out = check(base, pr, name, check_args(pr, name, case))
            if (code != 1 or expect not in out) and not os.path.isdir(os.path.join(base, rel)):
                # A fail case new in this pull request can show a rule main's check does not have yet. The
                # pull request's own script is never run here, so the case is checked on the push to main.
                print(f"INFO {label} {rel}: new fail case that main's check does not fail yet, "
                      "checked again on the push to main")
                continue
            if code != 1:
                report(False, label, f"{rel}: exit {code}, a fail case must exit 1", out)
                ok = False
                continue
            if expect not in out:
                report(False, label, f"{rel}: output does not contain expect.txt ({expect[:60]!r})", out)
                ok = False
                continue
            wanted = [e.strip() for e in expect.splitlines() if e.strip()]
            problem = [l.strip() for l in out.splitlines()
                       if any(e in l for e in wanted) and l.strip() not in every_run
                       and not l.strip().startswith("[ ]") and (name != "check-messages" or "FAIL" in l)]
            for r in rules:
                if any(re.search(r, l) for l in problem):
                    covered[r].append(rel)
        missing = [r for r, cs in covered.items() if not cs]
        if missing:
            report(False, label, "no fail case shows the rule(s): " + ", ".join(f"/{r}/" for r in missing))
            ok = False
        if ok:
            report(True, label, f"{len(fails)} fail case(s), {len(passes)} pass case(s), {len(rules)} rule(s) covered")


FINGERPRINT_ROOTS = ("scripts", ".github")


def fingerprint_roots(base, slug):
    return [os.path.join(base, top) for top in FINGERPRINT_ROOTS + (os.path.join("tests", "tickets", slug),)]


def clear_caches(base, slug):
    """Remove Python cache files left in main's copy by an earlier local run,
    before the first fingerprint. Ticket tests run with caching off, so a
    cache file that appears later is a real change."""
    for root in fingerprint_roots(base, slug):
        if os.path.islink(root):
            continue
        for d, dirs, fs in os.walk(root):
            for x in list(dirs):
                if x == "__pycache__" and not os.path.islink(os.path.join(d, x)):
                    shutil.rmtree(os.path.join(d, x))
                    dirs.remove(x)


def fingerprint(base, slug):
    """A hash of main's checks and of the ticket's tests. Ticket tests may run
    the pull request's scripts; if anything rewrites main's copy during the
    run, the result cannot be trusted. Nothing is left out: every file,
    folder and link counts, each recorded with its kind and a length prefix,
    so moving bytes between a name and its contents changes the hash."""
    h = hashlib.sha256()

    def put(*parts):
        for part in parts:
            b = part if isinstance(part, bytes) else str(part).encode("utf-8", "surrogateescape")
            h.update(len(b).to_bytes(8, "big"))
            h.update(b)

    for root in fingerprint_roots(base, slug):
        entries = []
        if os.path.lexists(root):
            entries.append(root)
            for d, dirs, fs in os.walk(root):
                entries.extend(os.path.join(d, x) for x in dirs + fs)
        for path in sorted(entries):
            rel = os.path.relpath(path, base)
            mode = os.lstat(path).st_mode
            if stat.S_ISLNK(mode):
                put("link", rel, os.readlink(path))
            elif stat.S_ISDIR(mode):
                put("dir", rel)
            elif stat.S_ISREG(mode):
                with open(path, "rb") as fh:
                    put("file", rel, fh.read())
            else:
                put("other", rel, stat.S_IFMT(mode))
    return h.hexdigest()


def read_criteria(path):
    out = []
    for line in open(path, encoding="utf-8").read().splitlines():
        m = CRITERION.match(line.strip())
        if m:
            out.append((m.group(1), m.group(2).rstrip().endswith("[kit]")))
    return out


def ticket_tests(base, pr, slug, tests_pr):
    """Build PR: main's copy of the ticket's tests must all pass on the PR's
    files. Test-writer PR (--tests-pr): the PR's new tests must all fail."""
    label = f"ticket {slug}"
    if not SLUG.match(slug):
        report(False, label, "is not a valid ticket name")
        return
    where = pr if tests_pr else base
    folder = os.path.join(where, "tests", "tickets", slug)
    crit = os.path.join(folder, "criteria.md")
    if not os.path.isfile(crit):
        report(False, label, ("the pull request" if tests_pr else "main") + f" has no tests/tickets/{slug}/criteria.md")
        return
    criteria = read_criteria(crit)
    if not criteria:
        report(False, label, "criteria.md lists no criterion as '- Cn: text'")
        return
    files = sorted(os.listdir(folder))
    if not become_subreaper():
        report(False, label, "this machine cannot stop processes a test leaves behind (Linux needed)")
        return
    clear_caches(base, slug)
    before = fingerprint(base, slug)
    # Test-writer PR on a ticket whose folder is already on main: a test the PR leaves unchanged is
    # not judged on fail-first; it is run to learn whether the ticket is built (at least one unchanged
    # non-kit test, and every one passes). A test the PR changes (a correction) must then pass on a
    # built ticket and fail on an unbuilt one. A test the PR adds must fail, as before.
    status, built, judged = {}, False, 0
    if tests_pr:
        on_main = os.path.join(base, "tests", "tickets", slug)
        def same(f):
            m, q = os.path.join(on_main, f), os.path.join(folder, f)
            if not os.path.isfile(m) or os.path.islink(m):
                return None
            if not os.path.isfile(q) or os.path.islink(q):
                return False
            with open(m, "rb") as x, open(os.path.join(folder, f), "rb") as y:
                return x.read() == y.read()
        for cid, kit in criteria:
            if kit:
                continue
            for t in [f for f in files if re.fullmatch(rf"test_{cid}(_\w+)?\.py", f)]:
                status[t] = {None: "new", True: "unchanged", False: "changed"}[same(t)]
        known = {cid for cid, _ in criteria}
        for f in files:
            m = re.fullmatch(r"test_(C\d+)(_\w+)?\.py", f)
            if f.startswith("test_C") and (not m or m.group(1) not in known or not os.path.isfile(os.path.join(folder, f)) or os.path.islink(os.path.join(folder, f))):
                report(False, label, f"{f} is not a test file of a criterion in criteria.md")
        if os.path.isdir(on_main):
            # Shared code a test imports (harness.py and the like) can change what an unchanged test does:
            # when any file other than a test or criteria.md differs from main, no test counts as unchanged.
            main_files = set(os.listdir(on_main))
            def same_tree(f):
                # A folder (fixtures and the like) is unchanged when every file under it, and nothing else, is.
                m, q = os.path.join(on_main, f), os.path.join(folder, f)
                if not os.path.isdir(m) or os.path.islink(m) or not os.path.isdir(q) or os.path.islink(q):
                    return same(f)
                walk = lambda r: sorted(os.path.relpath(os.path.join(d, n), r) for d, ds, ns in os.walk(r) for n in ns + [x for x in ds if os.path.islink(os.path.join(d, x))])
                a, b = walk(m), walk(q)
                return a == b and all(same(os.path.join(f, n)) for n in a)
            other = [f for f in main_files | set(files)
                     if not re.fullmatch(r"test_C\d+(_\w+)?\.py|criteria\.md", f)
                     and not (f in main_files and f in files and same_tree(f))]
            if other:
                print(f"INFO {label} changes {', '.join(sorted(other)[:5])}, so every test counts as changed")
                status = {t: ("changed" if v == "unchanged" else v) for t, v in status.items()}
            # A test-writer pull request may not remove a test, drop a criterion or turn one into [kit].
            gone = sorted(f for f in main_files if re.fullmatch(r"test_C\d+(_\w+)?\.py", f) and f not in files)
            if gone:
                report(False, label, "removes a test that is on main: " + ", ".join(gone[:5]))
            main_crit = read_criteria(os.path.join(on_main, "criteria.md")) if os.path.isfile(os.path.join(on_main, "criteria.md")) else []
            now = dict(criteria)
            for mcid, mkit in main_crit:
                if mcid not in now:
                    report(False, label, f"drops criterion {mcid}, which is on main")
                elif now[mcid] and not mkit:
                    report(False, label, f"marks criterion {mcid} [kit], which main tests")
        unchanged = [t for t, v in status.items() if v == "unchanged"]
        results = {}
        for t in unchanged:
            code, out = run_isolated([sys.executable, os.path.join(folder, t), pr], pr, TICKET_TEST_TIMEOUT)
            if code is None:
                report(False, label, f"{t} left a process that could not be stopped", out)
                return
            if fingerprint(base, slug) != before:
                report(False, label, f"main's checks or tests changed while {t} ran; the result cannot be trusted")
                return
            results[t] = code
            print(f"INFO {label} {t} is unchanged from main and " + ("passes" if code == 0 else f"fails (exit {code})"))
        built = bool(unchanged) and all(c == 0 for c in results.values())
        if unchanged:
            print(f"INFO {label} is " + ("built: every unchanged test passes, so a corrected test must pass"
                                         if built else "not built yet: a corrected test must fail"))
    for cid, kit in criteria:
        tests = [f for f in files if re.fullmatch(rf"test_{cid}(_\w+)?\.py", f)]
        if kit:
            print(f"KIT {cid}: left to the test kit, not decided here")
            continue
        if not tests:
            report(False, label, f"{cid} has no test file and is not marked [kit]")
            continue
        for t in tests:
            if status.get(t) == "unchanged":
                continue
            judged += 1
            code, out = run_isolated([sys.executable, os.path.join(folder, t), pr], pr, TICKET_TEST_TIMEOUT)
            if code is None:
                report(False, label, f"{t} left a process that could not be stopped", out)
                return
            if tests_pr and status.get(t) == "changed" and built:
                report(code == 0, label, f"{t} " + ("is a correction on a built ticket and passes, as it must" if code == 0
                                                    else f"is a correction on a built ticket and fails (exit {code}): it must pass"), out)
            elif tests_pr:
                report(code != 0, label, f"{t} " + ("fails before the build, as it must" if code != 0
                                                    else "already passes: a test written first must fail"), out)
            else:
                report(code == 0, label, f"{t} (exit {code})", out)
            if fingerprint(base, slug) != before:
                report(False, label, f"main's checks or tests changed while {t} ran; the result cannot be trusted")
                return

    if tests_pr and not judged:
        report(True, label, "no test added or corrected; the unchanged tests are information only")

def changed_scope(changed, tests_pr, slug):
    in_tickets = [p for p in changed if p.startswith("tests/tickets/")]
    workflows = [p for p in changed if p.startswith(".github/")]
    report(not workflows, "workflow-untouched",
           "no change under .github/" if not workflows
           else "a change to the workflows goes to a person, never through the gate: " + ", ".join(workflows[:5]))
    if not tests_pr:
        report(not in_tickets, "tests-untouched",
               "no change under tests/tickets/" if not in_tickets
               else "a build pull request may not change ticket tests: " + ", ".join(in_tickets[:5]))
        return
    own = f"tests/tickets/{slug}/"
    other = [p for p in changed if not p.startswith(own)]
    report(not other and bool(changed), "tests-pr",
           f"only {own} changed" if not other and changed
           else "a test-writer pull request may change only " + own + ": " + ", ".join(other[:5] or ["(no change listed)"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--pr", required=True)
    ap.add_argument("--changed")
    ap.add_argument("--ticket")
    ap.add_argument("--ticket-missing", action="store_true")
    ap.add_argument("--tests-pr", action="store_true")
    a = ap.parse_args()
    base, pr = os.path.realpath(a.base), os.path.realpath(a.pr)
    changed = []
    if a.changed:
        changed = [l.strip() for l in open(a.changed, encoding="utf-8") if l.strip()]

    if a.tests_pr and not (a.ticket and a.changed):
        report(False, "tests-pr", "needs --ticket and --changed")
    elif a.changed is not None:
        changed_scope(changed, a.tests_pr, a.ticket or "")
    repo_checks(base, pr, changed)
    self_test(base, pr)
    if a.ticket:
        ticket_tests(base, pr, a.ticket, a.tests_pr)
    elif a.ticket_missing:
        report(False, "ticket", "the pull request has no 'Ticket: <ticket>' line (write 'Ticket: none' for a change with no ticket)")
    print("Result: " + ("red, see the FAIL lines" if failed else "green"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
