"""C2: a profile stored in an older form is moved to the current form first,
words unchanged.

The folder under test holds the three old-form profiles of
fixtures/old-profiles/ and one current-form profile
(fixtures/current/claimwise.md), copied to a temp folder.

Asserts:
 1. `scripts/migrate-profiles.py <folder>` (no flag) exits 0 or 1, changes
    no file, and its output names each old-form file (quillmere, brindlecote,
    marrowby) and the old names it would change: Tier, Tier rationale,
    Changelog since last scan, What's actually true and Grade.
 2. `migrate-profiles.py <folder> --write` exits 0 and its output names each
    changed file. Each old-form file then equals its fixtures/expected/ copy
    line for line: only the Renamed fields table's names changed (keys,
    group values, headings, the Grade column); every other line, prose
    holding "Tier 1" or "food-grade" included, keeps its words exactly. The
    current-form file is byte for byte unchanged.
 3. A second `--write` exits 0 and changes no byte of any file.
 4. `scripts/check-data.py` on a data folder holding the migrated profiles
    (the check-data pass sample with its profiles/ replaced) exits 0 and no
    output line names an old name (RENAME lines included). Guard: the same
    folder before migration does print a RENAME line naming Tier.
 5. The rule: in docs/data-contract.md, the Renamed fields paragraph, and in
    rules/operating-rules.md section 9, the Old names after an update
    paragraph, each names migrate-profiles.py and says it runs without
    asking (see NO_ASK). Neither file, nor any other .md under rules/,
    templates/ or skills/, still holds "renames nothing without the
    operator's yes".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

OLD_FILES = ["quillmere.md", "brindlecote.md", "marrowby.md"]
CURRENT_FILE = "claimwise.md"
DRY_NAMES = ["Tier", "Tier rationale", "Changelog since last scan", "What's actually true", "Grade"]
NO_ASK = re.compile(r"(?i)\bwithout (?:asking|a question|the operator's yes|any question)\b|\bnever asks\b"
                    r"|\bdoes not ask\b|\bno question\b|\basks nothing\b|\bwith no question\b")
OLD_WORDING = "renames nothing without the operator's yes"


def folder(s, name):
    d = os.path.join(s.dir, name)
    h.copy_profiles(h.OLD_PROFILES, d)
    h.copy_profiles(h.CURRENT, d, names={CURRENT_FILE})
    return d


def stem(n):
    return n[:-3]


def migrate_part(root):
    errors = []
    with h.Scratch() as s:
        d = folder(s, "profiles")
        before = h.snapshot(d)

        # 1. Dry run.
        code, out = h.migrate(root, d, False)
        if code not in (0, 1):
            errors.append(f"migrate-profiles.py with no flag exits {code}: {h.short(out)}")
        if h.snapshot(d) != before:
            errors.append("migrate-profiles.py with no flag changed a file")
        for n in OLD_FILES:
            if stem(n) not in out:
                errors.append(f"migrate-profiles.py with no flag does not list {n}")
        for name in DRY_NAMES:
            if name.replace("'", "") not in out.replace("’", "'").replace("'", ""):
                errors.append(f"migrate-profiles.py with no flag does not name the old name {name!r}")

        # 2. Write.
        code, out = h.migrate(root, d, True)
        if code != 0:
            errors.append(f"migrate-profiles.py --write exits {code}: {h.short(out)}")
        for n in OLD_FILES:
            if stem(n) not in out:
                errors.append(f"migrate-profiles.py --write prints no line naming {n}")
        after = h.snapshot(d)
        if after.get(CURRENT_FILE) != before[CURRENT_FILE]:
            errors.append(f"migrate-profiles.py --write changed {CURRENT_FILE}, a current-form profile")
        for n in OLD_FILES:
            got = after.get(n, b"").decode("utf-8", "replace").splitlines()
            want = h.read_file(os.path.join(h.EXPECTED, n)).splitlines()
            orig = before[n].decode("utf-8").splitlines()
            if got == want:
                continue
            if len(got) != len(want):
                errors.append(f"{n}: migrated file has {len(got)} lines, not {len(want)} (a line was added or removed)")
            for i, (g, w) in enumerate(zip(got, want), 1):
                if g != w:
                    o = orig[i - 1] if i - 1 < len(orig) else ""
                    errors.append(f"{n} line {i}: was {o!r}, is {g!r}, should be {w!r}")

        # 3. A second run changes nothing.
        code, out = h.migrate(root, d, True)
        if code != 0:
            errors.append(f"a second migrate-profiles.py --write exits {code}: {h.short(out)}")
        again = h.snapshot(d)
        for n in sorted(set(after) | set(again)):
            if after.get(n) != again.get(n):
                errors.append(f"a second migrate-profiles.py --write changed {n}")

        # 4. check-data on the migrated profiles.
        old_data = h.data_folder(root, s, h.OLD_PROFILES, "data-before")
        code, out = h.check_data(root, old_data)
        if not re.search(r"(?m)^RENAME\b.*\bTier\b", out or ""):
            errors.append(f"guard: check-data.py on the old profiles names no RENAME for Tier: {h.short(out)}")
        mig = os.path.join(s.dir, "migrated")
        h.copy_profiles(d, mig, names=set(OLD_FILES))
        new_data = h.data_folder(root, s, mig, "data-after")
        code, out = h.check_data(root, new_data)
        if code != 0:
            errors.append(f"check-data.py on the migrated profiles exits {code}: {h.short(out)}")
        for name, line in h.old_name_lines(out):
            errors.append(f"check-data.py after migration still names {name}: {line}")
    return errors


def paragraph(text, opener):
    for b in h.blocks(text):
        if opener in b:
            return b
    return None


def rules_part(root):
    errors = []
    contract = h.read(root, h.CONTRACT)
    p = paragraph(contract, "**Renamed fields.**")
    if p is None:
        errors.append(f"{h.CONTRACT} has no Renamed fields paragraph")
    elif "migrate-profiles.py" not in p or not NO_ASK.search(p):
        errors.append(f"{h.CONTRACT}, Renamed fields: the paragraph does not say migrate-profiles.py runs without asking")
    s9 = h.section_of(h.read(root, h.RULES), 9)
    p = paragraph(s9 or "", "**Old names after an update.**")
    if p is None:
        errors.append(f"{h.RULES} section 9 has no Old names after an update paragraph")
    elif "migrate-profiles.py" not in p or not NO_ASK.search(p):
        errors.append(f"{h.RULES} section 9, Old names after an update: the paragraph does not say "
                      "migrate-profiles.py runs without asking")
    files = [h.CONTRACT]
    for top in ("rules", "templates", "skills"):
        for d, _, ns in os.walk(h.path(root, top)):
            files += [os.path.relpath(os.path.join(d, n), root) for n in ns if n.endswith(".md")]
    for rel in sorted(set(files)):
        body = h.read(root, rel).replace("’", "'")
        if OLD_WORDING in " ".join(body.split()):
            errors.append(f"{rel} still says \"{OLD_WORDING}\"")
    return errors


def run(root):
    errors = []
    for part in (migrate_part, rules_part):
        try:
            errors += part(root)
        except h.Fail as e:
            errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
