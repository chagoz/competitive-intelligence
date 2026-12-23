"""C2: a check on every pull request fails when a page style adds another
size.

Behavioural, so it does not matter which script holds the check:
- The PR tree is copied to a temporary folder (without .git and media).
- scripts/run-checks.py from that copy is run as docs/checks.md documents,
  with --base and --pr both on the copy and --changed listing
  the probed file (as the workflow passes the changed files): once on the
  unmodified copy, then once per probe on a copy where one page-kit style
  gains one rule with a size the design system does not name:
    probe A  kit.css            .size-probe-a{font-size:<a>px}
    probe B  kit.css            .size-probe-b{font:600 <b>px/1.3 Georgia,serif}
    probe C  new probe.css      .size-probe-c{font-size:<c>px}
    probe D  fonts.css (if it exists)  .size-probe-d{font-size:<d>px}
  <a> to <d> are the first sizes from a fixed candidate list that the PR's
  docs/design-system.md does not name (harness.py), so they are off-role.
  C and D make sure the check reads every page-kit style, not only kit.css.
- Each probe run must exit 1 and print a FAIL block (the FAIL line and the
  "     |" lines under it) that names the probe size as "<n>px".
- A FAIL block is "from the size check" when its check (first word after
  FAIL) is one a probe made fail, or its text says "size"/"sizes" or names
  any px value. The unmodified run must print no such block (so a check
  that is always red fails C2); other checks' FAIL blocks are allowed.
- Negative probe: kit.css gains `.size-probe-ok{font-size:<k>px}` where <k>
  is a size the roles table names. That run must also print no FAIL block
  from the size check.
- docs/checks.md must list the check: a table row that names the check of
  that FAIL line (its first word after FAIL) and says it checks "size".
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CANDIDATES = (19, 23, 29, 37, 13, 43, 9)
TIMEOUT = 600
SKIP_DIRS = {".git", "media", "node_modules", "__pycache__"}
SKIP_EXT = (".gif", ".png", ".jpg", ".jpeg", ".mp4", ".mov", ".webm", ".pdf", ".zip")


def copy_tree(src, dst):
    def ignore(d, names):
        return [n for n in names if n in SKIP_DIRS or n.lower().endswith(SKIP_EXT)]
    shutil.copytree(src, dst, ignore=ignore, symlinks=True)


def fail_blocks(out):
    """[(check name, block text)] for every FAIL line and the '|' lines under it."""
    blocks, cur = [], None
    for line in out.splitlines():
        if line.startswith("FAIL "):
            cur = [line]
            blocks.append(cur)
        elif cur is not None and re.match(r"\s+\|", line):
            cur.append(line)
        else:
            cur = None
    return [(b[0].split()[1] if len(b[0].split()) > 1 else "", "\n".join(b)) for b in blocks]


def names(block, size):
    return re.search(rf"(?<![\d.]){size}px\b", block) is not None


PX_ANY = re.compile(r"(?<![\w.])\d+(?:\.\d+)?px\b")
SIZE_WORD = re.compile(r"\bsizes?\b", re.I)


def size_block(name, block, check_names):
    """True when a FAIL block comes from the size check: its check is one a
    probe made fail, or its text says "size"/"sizes" or names a px value.
    Other checks' FAIL blocks do not count."""
    return name in check_names or bool(SIZE_WORD.search(block)) or bool(PX_ANY.search(block))


def run_checks(tree, workdir, changed_file="templates/page-kit/kit.css"):
    changed = os.path.join(workdir, "changed.txt")
    with open(changed, "w", encoding="utf-8") as fh:
        fh.write(changed_file + "\n")
    script = os.path.join(tree, "scripts", "run-checks.py")
    if not os.path.isfile(script):
        raise h.Fail("scripts/run-checks.py does not exist")
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script, "--base", tree, "--pr", tree,
                            "--changed", changed],
                           cwd=tree, capture_output=True, text=True, timeout=TIMEOUT, env=env,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        raise h.Fail(f"scripts/run-checks.py took more than {TIMEOUT}s")
    return p.returncode, p.stdout + p.stderr


def probe_tree(root, work, label, fname, rule):
    """A fresh copy of root whose templates/page-kit/<fname> gains rule."""
    tree = os.path.join(work, "probe" + label)
    copy_tree(root, tree)
    kit = os.path.join(tree, "templates", "page-kit", "kit.css")
    if not os.path.isfile(kit):
        raise h.Fail("templates/page-kit/kit.css does not exist")
    with open(os.path.join(tree, "templates", "page-kit", fname), "a", encoding="utf-8") as fh:
        fh.write("\n" + rule + "\n")
    return tree


def run(root):
    roles, _, _ = h.named_sizes(root)
    named = h.all_named(root)
    sizes = [c for c in CANDIDATES if c not in named]
    if len(sizes) < 4:
        raise h.Fail("the design system names nearly every candidate probe size: "
                     + ", ".join(map(str, CANDIDATES)))
    probes = [("A", sizes[0], "kit.css", ".size-probe-a{font-size:%dpx}" % sizes[0]),
              ("B", sizes[1], "kit.css", ".size-probe-b{font:600 %dpx/1.3 Georgia,serif}" % sizes[1]),
              ("C", sizes[2], "probe.css", ".size-probe-c{font-size:%dpx}" % sizes[2])]
    if os.path.isfile(os.path.join(root, "templates", "page-kit", "fonts.css")):
        probes.append(("D", sizes[3], "fonts.css", ".size-probe-d{font-size:%dpx}" % sizes[3]))
    ok_size = 14 if 14 in roles else sorted(roles)[0]
    errors = []
    work = tempfile.mkdtemp(prefix="page-text-sizes-")
    try:
        clean = os.path.join(work, "clean")
        copy_tree(root, clean)
        code0, out0 = run_checks(clean, work)
        clean_blocks = fail_blocks(out0)
        check_names = set()
        for label, size, fname, rule in probes:
            tree = probe_tree(root, work, label, fname, rule)
            code, out = run_checks(tree, work, "templates/page-kit/" + fname)
            shutil.rmtree(tree, ignore_errors=True)
            hits = [(n, b) for n, b in fail_blocks(out) if names(b, size)]
            if code != 1 or not hits:
                last = "\n".join(out.strip().splitlines()[-6:])
                errors.append(f"probe {label}: adding `{rule}` to templates/page-kit/{fname} does not give "
                              f"a FAIL line naming {size}px (run-checks exit {code}); last lines:\n{last}")
                continue
            check_names.update(n for n, _ in hits)
        # The unmodified copy must print no FAIL from the size check at all.
        own = [b for n, b in clean_blocks if size_block(n, b, check_names)]
        if own:
            errors.append("the unmodified copy (no off-role size added) already prints a FAIL from the "
                          "size check; it must be green there:\n" + "\n".join(own)[:800])
        rule = ".size-probe-ok{font-size:%dpx}" % ok_size
        tree = probe_tree(root, work, "OK", "kit.css", rule)
        code, out = run_checks(tree, work)
        bad = [b for n, b in fail_blocks(out) if size_block(n, b, check_names)]
        if bad:
            errors.append(f"negative probe: adding `{rule}` (a size the roles table names) to kit.css "
                          "gives a FAIL from the size check; it must be green there:\n" + "\n".join(bad)[:800])
        if check_names:
            doc = os.path.join(root, "docs", "checks.md")
            rows = [l for l in h.read(doc).splitlines() if l.strip().startswith("|")] if os.path.isfile(doc) else []
            listed = [n for n in check_names
                      if any(re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", r) and re.search(r"\bsizes?\b", r, re.I)
                             for r in rows)]
            if not listed:
                errors.append("docs/checks.md has no table row naming the check that failed ("
                              + ", ".join(sorted(check_names)) + ") and saying it checks text sizes ('size')")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(run)
