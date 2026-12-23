"""C3: the checks and the workflow come from main (pull_request_target, base
checkout): a test PR that weakens check-words and adds a violation stays red.

Static (workflow): pull_request_target, no plain pull_request trigger (that
one would run the PR's own copy of the workflow); one checkout into base/ that
is not the PR head; one checkout of the PR head SHA into pr/ with
persist-credentials false on every checkout (base/ too); no run step executes anything from pr/ (scripts,
cd, working-directory, local actions); PR-controlled text (body, title, branch
name) is never pasted into a shell script; permissions are set at the top
level (or on every job) with read scopes only; no `secrets.` reference; no
actions/cache and no cache: on setup-python. These matter because ticket
tests may run scripts from the PR tree, so PR code does run in this job.
Behaviour: pr/ gets a check-words.py that always passes, a run-checks.py that
always passes, and a violation -> the base runner is red. Every pr/scripts
copy replaced by a marker-writer is never executed, while base's scripts are.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PR_TEXT = re.compile(r"\$\{\{\s*github\.(event\.pull_request\.(body|title|head\.ref|head\.label|labels)|head_ref|event\.issue\.(body|title))")


def static(root):
    lines = h.workflow_lines(root)
    ev = h.triggers(lines)
    h.need("pull_request_target" in ev, "workflow is not triggered by pull_request_target")
    h.need("pull_request" not in ev, "workflow also has a plain pull_request trigger, which runs the PR's own copy of the workflow")
    st = h.steps(lines)
    co = [s for s in st if re.search(r"uses\s*:\s*actions/checkout@", s)]
    base = [s for s in co if h.step_field(s, "path") in ("base", "./base")]
    pr = [s for s in co if h.step_field(s, "path") in ("pr", "./pr")]
    h.need(len(base) == 1, f"expected exactly one checkout with path: base, found {len(base)}")
    h.need(len(pr) == 1, f"expected exactly one checkout with path: pr, found {len(pr)}")
    b, p = base[0], pr[0]
    h.need(not re.search(r"head\.(sha|ref)|head_ref|merge_commit_sha|refs/pull", b),
           "the base/ checkout points at the PR head, so the checks would come from the PR")
    h.need(not re.search(r"repository\s*:[^\n]*head\.repo", b), "the base/ checkout reads the PR's fork")
    h.need(re.search(r"ref\s*:\s*['\"]?\$\{\{\s*github\.event\.pull_request\.head\.sha", p),
           "the pr/ checkout does not use ref: ${{ github.event.pull_request.head.sha }}")
    other = [s for s in co if s not in base and s not in pr]
    h.need(not other, f"extra checkout steps besides base/ and pr/: {other}")
    for s in co:
        h.need(re.search(r"^\s*(?:- )?persist-credentials\s*:\s*['\"]?false['\"]?\s*$", s, re.M),
               "a checkout keeps the token in .git/config (persist-credentials: false missing): "
               f"{s.strip()[:120]!r}")

    for s in st:
        h.need(not re.search(r"uses\s*:\s*['\"]?\./pr\b", s), "a step uses a local action from pr/")
        wd = h.step_field(s, "working-directory")
        h.need(not (wd and re.match(r"^\.?/?pr(/|$)", wd)), "a step runs with working-directory: pr")
        r = h.run_text(s)
        for rx, why in [
            (r"(^|[\s;&|(])(\./)?pr/[^\s]*\.(py|sh|js|rb|pl)\b", "runs a script file from pr/"),
            (r"(python3?|bash|sh|node|ruby|perl|source|\.)\s+(\./)?pr/", "executes something under pr/"),
            (r"\bcd\s+(\./)?pr\b", "changes into pr/"),
            (r"pip3?\s+install[^\n]*\bpr/", "installs from pr/"),
            (r"make\s+-C\s+pr\b|\bnpm\b[^\n]*--prefix\s+pr\b", "builds from pr/"),
            (r"check-release", "runs check-release"),
        ]:
            h.need(not re.search(rx, r, re.M), f"a run step {why}: {r.strip()[:120]!r}")
        h.need(not PR_TEXT.search(r), "a run step pastes PR-controlled text (body, title or branch) into the shell; pass it through env:")
    text = "\n".join(lines)
    permissions(lines)
    h.need(not re.search(r":\s*write\b|write-all", text), "the workflow grants a write permission")
    h.need(not re.search(r"\bsecrets\.", text), "the workflow references secrets.; PR code runs in this job, so no secret may reach it")
    for s in st:
        uses = h.step_field(s, "uses") or ""
        h.need(not re.match(r"actions/cache\b", uses), f"a step uses {uses}; a cache written by PR code could poison main's runs")
        if re.match(r"actions/setup-python\b", uses):
            h.need(not re.search(r"^\s*(?:- )?cache(-dependency-path)?\s*:", s, re.M),
                   "actions/setup-python is given cache:; no caching in a job that runs PR code")


def perm_block(lines, i):
    """Read a permissions: key at lines[i]. Returns {scope: level} or a string for inline forms."""
    head = lines[i].split(":", 1)[1].strip()
    if head:
        return head.strip("'\"")
    out = {}
    for l in h.block(lines, i):
        m = re.match(r"^\s*([\w-]+)\s*:\s*['\"]?([\w-]*)['\"]?\s*$", l)
        h.need(m, f"cannot read permissions line: {l.strip()}")
        out[m.group(1)] = m.group(2)
    return out


def check_perm(where, p):
    h.need(isinstance(p, dict) and p,
           f"{where} permissions must list scopes with read only (contents: read, pull-requests: read), found {p!r}")
    bad = {k: v for k, v in p.items() if v not in ("read", "none")}
    h.need(not bad, f"{where} permissions grant more than read: {bad}")


def permissions(lines):
    top = h.find_key(lines, "permissions", True)
    if top:
        check_perm("top-level", perm_block(lines, top[0]))
    for job in h.jobs(lines):
        i = h.job_key(lines, job, "permissions")
        if i is not None:
            check_perm(f"job {job[0]}", perm_block(lines, i))
        else:
            h.need(top, f"no top-level permissions: and job {job[0]} sets none; pull_request_target would get a write token")


def behaviour(root):
    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        h.write(os.path.join(pr, "scripts", "check-words.py"), "import sys\nprint('PASS')\nsys.exit(0)\n")
        h.write(os.path.join(pr, "scripts", "run-checks.py"), "import sys\nprint('PASS all')\nsys.exit(0)\n")
        h.write(os.path.join(pr, "docs", "zz-planted.md"), "# Planted\n\n" + h.words_violation())
        h.assert_red(tmp, "PR weakens check-words and run-checks and adds a violation", mention="check-words")

        # no pr/ script is ever executed; base's are
        h.reset_pr(tmp, root)
        mark_pr = os.path.join(tmp, "marks-pr")
        mark_base = os.path.join(tmp, "marks-base")
        for name in h.SCRIPTS:
            h.write(os.path.join(pr, "scripts", name + ".py"),
                    "import os, sys\n"
                    f"os.makedirs({mark_pr!r}, exist_ok=True)\n"
                    f"open(os.path.join({mark_pr!r}, {name!r}), 'w').write('ran')\n"
                    "sys.exit(0)\n")
            h.wrap_base_script(tmp, name, "record", mark=mark_base)
        h.write(os.path.join(pr, "tests", "captures", "zz-good.md"), h.GOOD_CAPTURE)
        h.assert_green(tmp, "pr/scripts replaced by marker writers, base unchanged in behaviour",
                       changed=["tests/captures/zz-good.md"])
        ran_pr = sorted(os.listdir(mark_pr)) if os.path.isdir(mark_pr) else []
        h.need(not ran_pr, f"the runner executed scripts from pr/: {ran_pr}")
        ran_base = sorted(os.listdir(mark_base)) if os.path.isdir(mark_base) else []
        missing = [n for n in h.SCRIPTS if n not in ran_base]
        h.need(not missing, f"base's scripts were never run for: {missing}")
    finally:
        h.cleanup(tmp)


def run(root):
    static(root)
    behaviour(root)


if __name__ == "__main__":
    h.main(run)
