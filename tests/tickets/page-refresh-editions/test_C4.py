"""C4: a page kit change that alters how a block is built cannot merge without
its upgrade step for old pages.

Asserts:
 1. templates/page-kit/upgrades.py, loaded on its own (a separate
    `python3 -I -B` process run from <pr_root>), holds a dict UPGRADES with an
    entry for every kit version from 3 to templates/page-kit/VERSION, each a
    pair (description text, a function or None).
 2. run-checks.py, as CI runs it (`run-checks.py --base <pr_root> --pr <copy>
    --changed <list>`, the checks taken from <pr_root>), on temp copies of
    <pr_root> (.git left out), N being <pr_root>'s VERSION:
    (0) no change, an empty list: a line `PASS kit-upgrade`, no
        `FAIL kit-upgrade`;
    (a) snippets.html changed (the header snippet's class), VERSION N+1, an
        entry N+1 with None, the list naming snippets.html and VERSION:
        a `FAIL kit-upgrade` line;
    (b) the same with a function in the entry N+1: `PASS kit-upgrade`, no
        `FAIL kit-upgrade`;
    (c) only kit.css changed (one rule appended), VERSION N+1, entry N+1
        None, the list naming kit.css and VERSION: `PASS kit-upgrade`, no
        `FAIL kit-upgrade`;
    (d) VERSION N+1 with no entry for N+1 (kit.css changed so the
        kit-version check is met): a `FAIL kit-upgrade` line.
    Only the kit-upgrade lines are judged; the entry is added by appending
    `UPGRADES[N+1] = (...)` at the end of the copy's upgrades.py.
Exit 0 pass, 1 fail.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

LOAD = r'''
import importlib.util, json, sys
spec = importlib.util.spec_from_file_location("ci_kit_upgrades", "templates/page-kit/upgrades.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
u = getattr(m, "UPGRADES", None)
if not isinstance(u, dict):
    print(json.dumps({"error": "UPGRADES is not a dict"})); sys.exit(0)
out = {}
for k, v in u.items():
    ok = isinstance(v, tuple) and len(v) == 2 and isinstance(v[0], str) and (v[1] is None or callable(v[1]))
    out[str(k)] = {"int": isinstance(k, int) and not isinstance(k, bool), "ok": ok}
print(json.dumps({"entries": out}))
'''

FUNC = '''
def _planted_step(view):
    return view
'''


def table_part(root):
    if not os.path.isfile(h.path(root, h.UPGRADES)):
        return [f"{h.UPGRADES} is missing"]
    n = h.kit_version(root)
    code, out = h.run_script(root, ["-c", LOAD], timeout=60)
    try:
        data = json.loads((out or "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        return [f"{h.UPGRADES} cannot be loaded (exit {code}): {h.short(out, 400)}"]
    if "error" in data:
        return [f"{h.UPGRADES}: {data['error']}"]
    errors = []
    ent = data["entries"]
    for v in range(3, n + 1):
        e = ent.get(str(v))
        if e is None:
            errors.append(f"{h.UPGRADES} has no UPGRADES entry for kit version {v}")
        elif not (e["int"] and e["ok"]):
            errors.append(f"{h.UPGRADES}: the entry for {v} is not a whole-number key with (description, function or None)")
    return errors


def kit_upgrade_lines(out):
    lines = [l for l in (out or "").splitlines() if l.startswith(("PASS kit-upgrade", "FAIL kit-upgrade"))]
    return [l for l in lines if l.startswith("PASS")], [l for l in lines if l.startswith("FAIL")]


def checks_case(root, s, name, changes, entry, want_pass):
    """changes: set of 'snippets', 'css'. entry: None (no entry), 'none' or 'func'."""
    copy = h.copy_repo(root, os.path.join(s.dir, name))
    changed = []
    n = h.kit_version(root)
    if changes:
        if "snippets" in changes:
            p = os.path.join(copy, h.SNIPPETS)
            text = h.read_file(p)
            if '<div class="hdr">' not in text:
                raise h.Fail(f'{h.SNIPPETS} has no <div class="hdr"> to change')
            h.write(p, text.replace('<div class="hdr">', '<div class="hdr hdr-planted">', 1))
            changed.append(h.SNIPPETS)
        if "css" in changes:
            with open(os.path.join(copy, h.KIT_CSS), "a", encoding="utf-8") as f:
                f.write("\n.hdr-planted{gap:12px}\n")
            changed.append(h.KIT_CSS)
        h.raise_version(copy, n + 1)
        changed.append(h.VERSION)
        if entry == "none":
            h.add_upgrade(copy, n + 1, "", None)
        elif entry == "func":
            h.add_upgrade(copy, n + 1, FUNC, "_planted_step")
    lst = s.write(name + "-changed.txt", "".join(c + "\n" for c in changed))
    h.need_script(root, h.RUN_CHECKS)
    code, out = h.run_script(s.dir, [h.path(root, h.RUN_CHECKS), "--base", root, "--pr", copy, "--changed", lst],
                             timeout=1200)
    passes, fails = kit_upgrade_lines(out)
    desc = {"case0": "no change", "case-a": "snippets.html changed, VERSION raised, entry None",
            "case-b": "snippets.html changed, VERSION raised, entry with a function",
            "case-c": "only kit.css changed, VERSION raised, entry None",
            "case-d": "kit.css changed, VERSION raised, no entry"}[name]
    if want_pass and (fails or not passes):
        return [f"run-checks.py ({desc}): want PASS kit-upgrade, got " + (fails[0] if fails else "no kit-upgrade line")]
    if not want_pass and not fails:
        return [f"run-checks.py ({desc}): want FAIL kit-upgrade, got " + (passes[0] if passes else "no kit-upgrade line")]
    return []


def checks_part(root):
    errors = []
    with h.Scratch() as s:
        for name, changes, entry, want in (("case0", set(), None, True),
                                           ("case-a", {"snippets"}, "none", False),
                                           ("case-b", {"snippets"}, "func", True),
                                           ("case-c", {"css"}, "none", True),
                                           ("case-d", {"css"}, None, False)):
            try:
                errors += checks_case(root, s, name, changes, entry, want)
            except h.Fail as e:
                errors.append(f"{name}: {e}")
    return errors


def run(root):
    errors = []
    for part in (table_part, checks_part):
        try:
            errors += part(root)
        except h.Fail as e:
            errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
