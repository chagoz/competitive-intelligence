"""C4: scripts/check-data.py prints a TO FIX line for stored editions
(outputs/) dated from 2026-12-10, and new content in profiles (new-form items
and new Signal history rows), that hold "Prepared by", a signature line
"<name> x Claude", or the level word "Medium". Such a fault never makes the
store misshaped: exit 0, no MISSHAPED, MISSING or STOP line. Old lines of a profile are never checked for
them, even once the profile is new-form: a profile keeps its old
"Last scan ... x Claude" footer and old prose until a run rewrites them. Tier keeps today's reporting
(a RENAME line, exit 0). The banned words come from the file that owns them
(rules/language-guidelines.md or docs/data-contract.md), not from a list
kept only in the script.

Fixtures: fixtures/data/new-profile.md (a new-form profile) and
fixtures/data/new-edition.md (a weekly digest), stored as
outputs/weekly/2026-12-14-weekly-3.md.
1. Clean: the two together exit 0 with no TO FIX line. The profile with Tier and Tier rationale
   keys (value Tier 1 · Direct) exits 0 with a RENAME line naming Tier.
   The profile with old lines holding the words (a closing
   "*Last scan: December 1, 2026 · Tamsin Vell x Claude*" footer, a
   "*Prepared by Tamsin Vell.*" line under What they are, "🟡 Medium 3/5" in
   the old prose item with no part lines) exits 0 and no line names a word.
   The signature rule reads a signature line, not " x Claude" anywhere: a
   line that is only "<name> x Claude" (emphasis and a trailing " · <date>"
   allowed), or the old "Last scan: ... · <name> x Claude" form. So "The
   Sorrel x Claude connector shipped the same week." in the new What
   changed item's body, in the weekly edition's body, and a complete new
   Signal history row "They shipped the Sorrel x Claude connector" exit 0
   and no line names a signature or x Claude.
2. Planted, one data folder each, exit 0 with no MISSHAPED, MISSING or STOP
   line, and a TO FIX line holding the file's name and the fault ("Prepared
   by"; "Medium"; "x Claude" or "signature"):
   the weekly edition with a Prepared by line; the weekly edition with
   "🟡 Medium 3/5"; a flash edition 2026-12-11-flash.md with a signature
   line; in the profile's new What changed item, a signature line, the part
   "- Threat: Medium 3/5", a Prepared by line; a new Signal history row
   whose Threat cell is "🟡 Medium 3/5".
   Also the weekly edition ending with the old signature form
   "*Last scan: December 14, 2026 · Tamsin Vell x Claude*".
3. The owning file: rules/language-guidelines.md or docs/data-contract.md
   has a line naming "Medium" with Moderate or a negation (never, no, not,
   avoid), and a line naming "Prepared by".
4. Swap: <pr_root> is copied to a temp folder (tests/ and .git left out) and
   in every .md file of the copy "Prepared by" becomes "Readied by" and
   "Medium" becomes "Middling". The copy's check-data.py, run with the
   copy's contract, then exits 0 on an edition holding "Prepared by" and
   "Medium 3/5" and prints no TO FIX line naming them, and on one holding
   "Readied by" and "Middling 3/5" exits 0 with a TO FIX line naming each.
   A list kept in the script fails this.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# Correction 2026-12-20 (ticket every-row-talk-implement): every Signal history row carries Talk or Implement,
# corporate events included. The fixture's new Acquisition row 2026-12-02 (Read and Title filled) has an empty
# Talk/Implement cell, which is now a TO FIX fault, so the clean profile grades it Implement here. The fixture
# file stays as it is, so the other tests of this folder stay byte-identical to main.
ACQ_BARE = "| 2026-12-02 | Acquisition | They bought a small label-checking team | | |"
ACQ_GRADED = "| 2026-12-02 | Acquisition | They bought a small label-checking team | 🔧 Implement | |"


def clean_profile():
    """fixtures/data/new-profile.md with its Acquisition row graded Implement (Threat still empty)."""
    return h.replace_once(h.fixture("new-profile.md"), ACQ_BARE, ACQ_GRADED)

WEEKLY = "outputs/weekly/2026-12-14-weekly-3.md"
FLASH = "outputs/flash/2026-12-11-flash.md"
PROFILE = "profiles/sorrel.md"
TITLE = "# Competitive Intelligence Digest #3\n"
SIGN = "\n---\n\n*Tamsin Vell x Claude · 2026-12-14*\n"
SIGN_WORDS = ["x claude", "signature"]
ITEM_BODY = "Agencies can now store the proof behind a claim next to the artwork.\n"
IN_TEXT = "The Sorrel x Claude connector shipped the same week.\n"
NEW_ROW_IN_TEXT = ("| 2026-12-11 | Signal | They shipped the Sorrel x Claude connector | 🔧 Implement | 🔴 High 4/5 | "
                   "`Self-declared` `✅ Confirmed` release notes | | 2026-12-12 | Sorrel x Claude connector shipped |")
EDITION_LINE = "[Self-declared], Sorrel release notes, 8 December 2026."
LAST_SCAN = "\n---\n\n*Last scan: December 14, 2026 · Tamsin Vell x Claude*\n"
NEW_ROW_MEDIUM = ("| 2026-12-10 | Signal | They added vault exports | 🔧 Implement | 🟡 Medium 3/5 | "
                  "`Self-declared` `✅ Confirmed` release notes | | 2026-12-12 | Vault exports added |")


def copy_repo(root, dest):
    shutil.copytree(root, dest, ignore=lambda d, names: [n for n in names if n in (".git", "tests")
                                                         and os.path.samefile(d, root)])
    for d, _, fs in os.walk(dest):
        for f in fs:
            if f.endswith(".md"):
                p = os.path.join(d, f)
                try:
                    t = open(p, encoding="utf-8").read()
                except UnicodeDecodeError:
                    continue
                n = t.replace("Prepared by", "Readied by").replace("Medium", "Middling")
                if n != t:
                    open(p, "w", encoding="utf-8").write(n)


def run(root, scratch):
    errors = []
    profile, edition = clean_profile(), h.fixture("new-edition.md")

    # 1. Clean
    code, out = h.check_data(root, h.data_folder(scratch, {PROFILE: profile, WEEKLY: edition}))
    if code != 0 or h.to_fix_lines(out):
        errors.append(f"check-data.py on a clean new-form profile and a clean new edition exits {code}; it must exit 0 "
                      "and print no TO FIX line:\n" + h.short(out))
    tier = h.replace_once(profile, "Group: 1 · Direct\n", "Tier: Tier 1 · Direct\n")
    tier = h.replace_once(tier, "Group rationale:", "Tier rationale:")
    code, out = h.check_data(root, h.data_folder(scratch, {PROFILE: tier, WEEKLY: edition}))
    if code != 0 or not h.has_line(out, "RENAME", "Tier"):
        errors.append(f"check-data.py on a new-form profile still using Tier exits {code}; it must exit 0 and print "
                      "a RENAME line naming Tier, as today:\n" + h.short(out))

    old_lines = h.replace_once(profile, "selling to the marketing leads we sell to.\n",
                               "selling to the marketing leads we sell to.\n\n*Prepared by Tamsin Vell.*\n")
    old_lines = h.replace_once(old_lines, "No history view was seen in the demo.\n",
                               "No history view was seen in the demo. 🟡 Medium 3/5.\n")
    old_lines += "\n---\n\n*Last scan: December 1, 2026 · Tamsin Vell x Claude*\n"
    code, out = h.check_data(root, h.data_folder(scratch, {PROFILE: old_lines, WEEKLY: edition}))
    said = [l.strip() for l in (out or "").splitlines()
            if l.strip().startswith(("-", "MISSHAPED", h.LABEL)) and re.search(r"prepared by|medium|x claude|signature", l, re.I)]
    if code != 0 or said:
        errors.append(f"check-data.py on a new-form profile whose OLD lines (a Last scan footer signed x Claude, a "
                      f"Prepared by line outside any item, Medium in an old prose item) hold the words exits {code}; it "
                      "must exit 0 and name no word: only new items, new rows and new editions are checked:\n"
                      + h.short(out, 500))

    # The words " x Claude" inside a sentence are not a signature line.
    in_text_p = h.add_row(h.replace_once(profile, ITEM_BODY, ITEM_BODY + IN_TEXT), NEW_ROW_IN_TEXT)
    in_text_e = h.replace_once(edition, EDITION_LINE, EDITION_LINE + "\n" + IN_TEXT.strip())
    code, out = h.check_data(root, h.data_folder(scratch, {PROFILE: in_text_p, WEEKLY: in_text_e}))
    said = [l.strip() for l in (out or "").splitlines() if re.search(r"x claude|signature", l, re.I)]
    if code != 0 or said:
        errors.append(f"check-data.py on a new item body, a new Signal history row and a new edition saying \"the "
                      f"Sorrel x Claude connector shipped\" exits {code}; it must exit 0 and name no signature: the rule "
                      "matches a signature line (only \"<name> x Claude\", or \"Last scan ... · <name> x Claude\"), "
                      "not \" x Claude\" anywhere:\n" + h.short(out, 500))

    # 2. Planted faults
    cases = [
        ("weekly edition with a Prepared by line", {PROFILE: profile, WEEKLY: h.replace_once(
            edition, TITLE, TITLE + "\n*Prepared by Tamsin Vell, 14 December 2026.*\n")},
         "2026-12-14-weekly-3", ["prepared by"]),
        ("weekly edition with Medium 3/5", {PROFILE: profile, WEEKLY: h.replace_once(
            edition, "🔴 High 4/5", "🟡 Medium 3/5")}, "2026-12-14-weekly-3", ["medium"]),
        ("flash edition with a signature line", {PROFILE: profile, WEEKLY: edition, FLASH:
            "# Flash Report: Do agencies reach our buyers?\n\n**Sorrel opened agency seats**\\\n"
            "🔧 Implement · 🔴 High 4/5.\n" + SIGN}, "2026-12-11-flash", SIGN_WORDS),
        ("weekly edition ending with the old \"Last scan ... x Claude\" signature", {PROFILE: profile, WEEKLY:
            edition + LAST_SCAN}, "2026-12-14-weekly-3", SIGN_WORDS),
        ("new item of a new-form profile with a signature line", {PROFILE: h.replace_once(
            profile, ITEM_BODY, ITEM_BODY + "*Tamsin Vell x Claude · 2026-12-12*\n"), WEEKLY: edition},
         "sorrel", SIGN_WORDS),
        ("new item of a new-form profile with Threat: Medium 3/5", {PROFILE: h.replace_once(
            profile, "- Threat: High 4/5", "- Threat: Medium 3/5"), WEEKLY: edition}, "sorrel", ["medium"]),
        ("new item of a new-form profile with a Prepared by line", {PROFILE: h.replace_once(
            profile, ITEM_BODY, ITEM_BODY + "*Prepared by Tamsin Vell.*\n"), WEEKLY: edition},
         "sorrel", ["prepared by"]),
        ("new Signal history row of a new-form profile with Medium 3/5", {PROFILE: h.add_row(profile, NEW_ROW_MEDIUM),
                                                                         WEEKLY: edition}, "sorrel", ["medium"]),
    ]
    for label, files, name, words in cases:
        code, out = h.check_data(root, h.data_folder(scratch, files))
        errors += h.not_misshaped(out, code, f"a {label}")
        if not h.to_fix_any(out, name, words):
            errors.append(f"check-data.py on a {label} prints no TO FIX line naming {name} and one of {words}:\n"
                          + h.short(out, 400))

    # 3. The owning file
    owners = h.read(root, "rules/language-guidelines.md") + "\n" + h.read(root, h.CONTRACT)
    if not any(re.search(r"\bMedium\b", l) and re.search(r"\bModerate\b|\b(never|no|not|avoid)\b", l, re.I)
               for l in owners.splitlines()):
        errors.append("neither rules/language-guidelines.md nor docs/data-contract.md has a line banning the level word "
                      "Medium (a line naming Medium with Moderate or never, no, not, avoid)")
    if "Prepared by" not in owners:
        errors.append("neither rules/language-guidelines.md nor docs/data-contract.md names \"Prepared by\"")

    # 4. Swap the words in the owning files; the script must follow them
    repo = os.path.join(scratch, "repo")
    copy_repo(root, repo)
    script, contract = os.path.join(repo, h.CHECK_DATA), os.path.join(repo, h.CONTRACT)
    old_words = h.replace_once(edition, TITLE, TITLE + "\n*Prepared by Tamsin Vell, 14 December 2026.*\n")
    old_words = h.replace_once(old_words, "🔴 High 4/5", "🟡 Medium 3/5")
    code, out = h.check_data(root, h.data_folder(scratch, {PROFILE: profile, WEEKLY: old_words}), script, contract)
    if code != 0 or h.to_fix(out, "Prepared by") or h.to_fix(out, "Medium") or h.misshaped_lines(out):
        errors.append(f"with \"Prepared by\" and \"Medium\" renamed in every .md file of a copy of the repo, the copy's "
                      f"check-data.py still flags an edition holding them (exit {code}): the banned words are kept in the "
                      "script, not read from the file that owns them:\n" + h.short(out, 400))
    new_words = old_words.replace("Prepared by", "Readied by").replace("Medium", "Middling")
    code, out = h.check_data(root, h.data_folder(scratch, {PROFILE: profile, WEEKLY: new_words}), script, contract)
    if code != 0 or not h.to_fix(out, "Readied by") or not h.to_fix(out, "Middling"):
        errors.append(f"with \"Prepared by\" renamed \"Readied by\" and \"Medium\" renamed \"Middling\" in every .md file "
                      f"of a copy of the repo, the copy's check-data.py exits {code} on an edition holding the new words; "
                      "it must exit 0 and print a TO FIX line naming each:\n" + h.short(out, 400))
    return errors


if __name__ == "__main__":
    h.main(run)
