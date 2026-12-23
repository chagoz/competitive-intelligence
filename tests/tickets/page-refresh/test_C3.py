"""C3: a change to the page kit is not safe to merge until a test shows an old
page and an old profile brought up to date (merge rule and automatic check).

Asserts:
 1. Merge rule. A planted pull request copy of <pr_root> (in a temp folder,
    .git left out) with one line appended to templates/page-kit/kit.css and
    nothing else changed, checked by <pr_root>'s own run-checks.py as CI
    runs it (`run-checks.py --base <pr_root> --pr <copy> --changed
    <list>`, the list naming templates/page-kit/kit.css): exits 1 and
    prints a FAIL line holding "page kit changed without a new kit
    version".
 2. The same copy with templates/page-kit/VERSION also raised by one (and
    listed as changed): no line holds that phrase, and no FAIL line names
    the kit version (a FAIL line holding "kit version" or "VERSION").
 3. Brought up to date. fixtures/old-page/profiles-page-cobalt.html (old,
    page-version.py says OLD unknown) and the old-form profiles of
    fixtures/old-profiles/, copied to a temp folder: migrate-profiles.py
    --write on the profiles, then render-profiles.py <profiles> <the old
    page's path> --address <address> (same file, same address) exit 0;
    page-version.py on the page then prints CURRENT <VERSION> and exits 0;
    the page carries the address in data-address; and for each profile,
    `digest_check.py parity <migrated profile> --rendered <page> --view
    <file name without .md>` passes.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PHRASE = "page kit changed without a new kit version"
KIT_CSS = "templates/page-kit/kit.css"


def run_checks(root, copy, changed, s, name):
    lst = s.write(name, "\n".join(changed) + "\n")
    h.need_script(root, h.RUN_CHECKS)
    code, out, _ = h.run_script(s.dir, [h.path(root, h.RUN_CHECKS), "--base", root, "--pr", copy, "--changed", lst],
                                timeout=1200)
    return code, out


def merge_rule_part(root):
    errors = []
    with h.Scratch() as s:
        copy = h.copy_repo(root, os.path.join(s.dir, "pr"))
        with open(os.path.join(copy, KIT_CSS), "a", encoding="utf-8") as f:
            f.write("\n/* planted: a kit change with no new kit version */\n")
        code, out = run_checks(root, copy, [KIT_CSS], s, "changed-1.txt")
        if code != 1 or not any(l.startswith("FAIL") and PHRASE in l for l in out.splitlines()):
            errors.append(f"run-checks.py on a copy changing kit.css alone exits {code} with no FAIL line "
                          f"'{PHRASE}': {h.short(out, 600)}")
        vpath = os.path.join(copy, h.VERSION)
        if not os.path.isfile(vpath):
            errors.append(f"{h.VERSION} is missing, so the kit version cannot be raised")
            return errors
        n = h.kit_version(copy)
        h.write(vpath, f"{n + 1}\n")
        code, out = run_checks(root, copy, [KIT_CSS, h.VERSION], s, "changed-2.txt")
        bad = [l for l in out.splitlines() if PHRASE in l or (l.startswith("FAIL") and re.search(r"(?i)kit version|VERSION", l))]
        if bad:
            errors.append("run-checks.py on a copy changing kit.css and raising VERSION still fails the kit rule: "
                          + " | ".join(bad[:3]))
    return errors


def up_to_date_part(root):
    errors = []
    n = h.kit_version(root)
    with h.Scratch() as s:
        page = s.write("site/profiles.html", h.read_file(h.OLD_PAGE))
        code, out, v = h.page_version(root, page)
        if v != ("OLD", "unknown") or code != 1:
            errors.append(f"precondition: page-version.py on the old page says {v} (exit {code}), not OLD unknown (exit 1)")
        d = h.copy_profiles(h.OLD_PROFILES, os.path.join(s.dir, "profiles"))
        code, out = h.migrate(root, d, True)
        if code != 0:
            return errors + [f"migrate-profiles.py --write on the old profiles exits {code}: {h.short(out)}"]
        code, out, _ = h.render(root, d, page)
        if code != 0:
            return errors + [f"render-profiles.py on the migrated profiles exits {code}: {h.short(out)}"]
        code, out, v = h.page_version(root, page)
        if v != ("CURRENT", str(n)) or code != 0:
            errors.append(f"after the rebuild page-version.py says {v and ' '.join(v)} (exit {code}), not CURRENT {n}")
        built = h.read_file(page)
        if f'data-address="{h.ADDRESS}"' not in built:
            errors.append("the rebuilt page does not carry the --address value in data-address")
        for name in sorted(os.listdir(d)):
            if not name.endswith(".md"):
                continue
            ok, out = h.parity(root, os.path.join(d, name), page, name[:-3])
            if not ok:
                errors.append(f"parity fails for {name} on the rebuilt page: {h.short(out, 500)}")
    return errors


def run(root):
    errors = []
    for part in (merge_rule_part, up_to_date_part):
        try:
            errors += part(root)
        except h.Fail as e:
            errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
