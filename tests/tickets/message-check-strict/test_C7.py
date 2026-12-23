"""C7: an emoji must be on the emoji list. In skills mode, a message block
whose bold title line opens with an emoji that is not in the tables of THE
EMOJI SYSTEM in rules/language-guidelines.md fails; the list is read from
that file. `scripts/check-messages.py --changelog <root>` fails when an
update headline of <root>/CHANGELOG.md (`` `x.y.z` · date. **headline** ``)
holds an emoji not on that list.

A FAIL line for this rule holds the word "emoji" (any case). Every case
is a fresh copy of <pr_root> in a temp folder. 🦄 is not on the list; 🧭
and 🗺️ are. To plant 🦄 on the list, the test adds a row `| 🦄 | A planted
meaning | Planted |` (as many cells as the header) under the separator of
the first table in the copy's THE EMOJI SYSTEM section.
Skills mode (`python3 <copy>/scripts/check-messages.py --skills <copy>`,
every skills/*/SKILL.md and templates/*.md removed, a planted
skills/x/SKILL.md with one otherwise clean block):
- title `**🦄 Which plan goes to Claimwise?**`: exit 1 and a FAIL line naming
  skills/x/SKILL.md, "emoji" and a line inside the block.
- title `**🗺️ Which plan goes to Claimwise?**`: exit 0, no FAIL line.
- title `**🦄 Which plan goes to Claimwise?**` with 🦄 planted on the list:
  exit 0, no FAIL line.
Changelog mode (`python3 <copy>/scripts/check-messages.py --changelog
<copy>`, the copy's CHANGELOG.md replaced by a planted one with two
updates, `9.9.1` and `9.9.0`):
- the `9.9.0` headline `**🦄 Example Pay gets a planted update.**`, and in
  another case `**Example Pay gets a 🦄 planted update.**`: exit 1 and a
  FAIL line naming CHANGELOG.md, "emoji" and the headline's line number.
- the headline `**🧭 Example Pay gets a planted update.**`: exit 0, no FAIL
  line.
- a headline with no emoji, and 🦄 in the update's text after the
  headline: exit 0, no FAIL line.
- the 🦄 headline with 🦄 planted on the list: exit 0, no FAIL line.
- the repo's own CHANGELOG.md (`--changelog <pr_root>`, run from a temp
  folder): exit 0, no FAIL line.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# No option carries a mark (owner's decision, setup-asks-only), so the clean
# block's options are unmarked; harness.GOOD still carries the old mark.
GOOD = ["Keep the plan", "Change it"]

NEW = "🦄"
QUESTION = "Which plan goes to Claimwise?"


def emoji_fails(out, rel, lo, hi):
    return [l for l in h.fail_lines(out) if rel in l and re.search(r"emoji", l, re.I)
            and any(h.has_num(l, k) for k in range(lo, hi + 1))]


def changelog(headline, body="It changes how Claimwise reads the planted page."):
    lines = ["# Changelog", "", "*A planted changelog.*", "", "---", "", "## December 2026", "",
             "`9.9.1` · 14 December. **Claimwise gets a planted fix.**", "",
             f"`9.9.0` · 13 December. **{headline}** {body}", ""]
    return "\n".join(lines) + "\n", 11


def test(root):
    errors = []
    work = h.workdir()
    n = [0]

    def fresh(wipe=True, planted=False):
        n[0] += 1
        c = h.copy_root(root, os.path.join(work, f"c{n[0]}"), wipe=wipe)
        if planted:
            h.add_emoji(c, NEW)
        return c

    try:
        for emoji, planted, bad in ((NEW, False, True), ("🗺️", False, False), (NEW, True, False)):
            c = fresh(planted=planted)
            text, spans = h.doc(h.block(GOOD, question=f"**{emoji} {QUESTION}**"))
            h.write(c, h.PLANT_SKILL, text)
            code, out = h.skills_mode(c)
            lo, hi, _ = spans[0]
            what = f"skills mode, title opening with {emoji}" + (" planted on the emoji list" if planted else "")
            if bad and (code != 1 or not emoji_fails(out, h.PLANT_SKILL, lo, hi)):
                errors.append(f"{what}: expected exit 1 and a FAIL line naming {h.PLANT_SKILL}, 'emoji' and a line "
                              f"from {lo} to {hi}; got exit {code}:\n" + h.tail(out))
            if not bad and (code != 0 or h.fail_lines(out)):
                errors.append(f"{what}: expected exit 0 and no FAIL line, got exit {code}:\n" + h.tail(out))

        cases = [
            (f"{NEW} Example Pay gets a planted update.", None, False, True),
            (f"Example Pay gets a {NEW} planted update.", None, False, True),
            ("🧭 Example Pay gets a planted update.", None, False, False),
            ("Example Pay gets a planted update.", f"Claimwise reads it {NEW} on the planted page.", False, False),
            (f"{NEW} Example Pay gets a planted update.", None, True, False),
        ]
        for headline, body, planted, bad in cases:
            c = fresh(wipe=False, planted=planted)
            text, line = changelog(headline, body) if body else changelog(headline)
            h.write(c, h.CHANGELOG, text)
            code, out = h.changelog_mode(c)
            what = (f"changelog mode, headline {headline!r}" + (f", text {body!r}" if body else "")
                    + (f", {NEW} planted on the emoji list" if planted else ""))
            if bad and (code != 1 or not emoji_fails(out, h.CHANGELOG, line, line)):
                errors.append(f"{what}: expected exit 1 and a FAIL line naming {h.CHANGELOG}, 'emoji' and line "
                              f"{line}; got exit {code}:\n" + h.tail(out))
            if not bad and (code != 0 or h.fail_lines(out)):
                errors.append(f"{what}: expected exit 0 and no FAIL line, got exit {code}:\n" + h.tail(out))

        code, out = h.run_py(os.path.join(root, h.CHECK), ["--changelog", root], work)
        if code != 0 or h.fail_lines(out):
            errors.append(f"changelog mode on the repo: expected exit 0 and no FAIL line, got exit {code}:\n"
                          + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
