"""C4: the page check passes on a whole page as Notion and Claude Docs
really return it (monthly, flash and profile), and still fails when a row,
quote or score is dropped.

Fixtures in fixtures/c4/ beside this test (invented Groundline world, whole
pages, every section, not only the five blocks). Each keeps the shape of
what Notion's fetch and a Claude doc's Markdown export returned in the live
publish of 14 Dec 2026, with every word replaced:
  flash-report.md      a stored flash report (all twelve parts)
  flash-notion.md      its page body as Notion's fetch returns it
  flash-doc.md         its Claude doc as the Markdown export returns it
  monthly-review.md    a stored monthly review (all nine parts, Theme Watch
                       with active, quiet and unread themes; unread themes
                       as a gap line, never rows)
  monthly-notion.md, monthly-doc.md
  profile-inkhaus.md   a stored group 1 profile in the item shape, with
                       every section, Signal history and Working record
  profile-notion.md, profile-doc.md
  profile-fields.json  the profile's Notion page properties, built per the
                       guide's Profile fields row (Threat score as the
                       select "🔴 High 4", Group as "1 · Direct"), passed
                       with --fields on both layers (a doc has no field
                       form yet: Not built yet)

The Notion shape: <b>, <i><span color="gray">...</span></i>, <br />, \\[ \\],
<code> chips, a grey span split around each link, <callout icon=""
color="blue_bg">, callouts with icon="💚" and icon="⚠️", tables returned as
pipe tables (cells holding <br /> and spans), <toggle>, <p />, blank lines
between blocks. The doc shape: the doc title as a "# " line, a byline line
with " · ", bold "## **...**" section titles, a "\\" hard break, &#91; and \\[
escapes, quote continuation lines without ">", each callout a one-cell table
("| --- |") whose paragraphs the export joins with spaces and whose line
breaks it writes as <br>, the Working record open after a divider, a
profile with no Working record or Signal history.

Each parity run is, from <pr_root>, on copies in a temp folder outside it:
  python3 -I -B skills/weekly-digest/digest_check.py parity <stored>
      --rendered <render> [--fields profile-fields.json]
A pass is exit 0 with a PASS line; a fail is exit 1 with a FAIL line.

Checks:
 1. each of the six real-shape returns passes;
 2. each planted fault below, on each layer, fails.
    Flash: a vocabulary table row dropped, a strategy table row dropped, a
    user quote dropped, a user quote's words changed, a score changed, a
    score dropped, a What's for us callout's words changed, a What's for us
    callout dropped, a Talk tag turned Implement, a section dropped.
    Monthly: a Stories that built row dropped, a Who owns whom change
    dropped, a Theme Watch item dropped, a key learning's score changed, a
    key learning's score dropped (its whole meta line), a key learning's
    Implement tag turned Talk, a Theme Watch Talk tag turned Implement, a
    What's for us callout's words changed, a What's for us callout dropped,
    a section dropped.
    Profile: an item dropped, an item's score changed, an item's score
    dropped (its whole meta line), an item's Talk tag turned Implement, a reality check verdict turned Implement, a bet's
    evidence tag changed, a Where we win item dropped, the Where we win
    callout dropped, a section dropped; also the Threat score property
    changed, on both layers (the doc run gets the same --fields).
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

N, D = "notion", "doc"
C4 = "c4/"

# An edit is ("sub", old, new): old must stand exactly once; or ("cut",
# start, end): the text from start up to, not including, end (start once,
# end after it).
FLASH = [
    ("a vocabulary table row dropped", {
        N: [("sub", '| 3 Dec 2026 | Brandsure: the claim module "in design" | 🗣️ Talk |\n', "")],
        D: [("sub", '| 3 Dec 2026 | Brandsure: the claim module "in design" | 🗣️ Talk |\n', "")]}),
    ("a strategy table row dropped", {
        N: [("sub", "| Leave checking to advisers | Fernwood Advisory | People review the file by hand, and the tool only routes it |\n", "")],
        D: [("sub", "| Leave checking to advisers | Fernwood Advisory | People review the file by hand, and the tool only routes it |\n", "")]}),
    ("a user quote dropped", {
        N: [("sub", '> "It caught a risky claim before the client ever saw the file."<br />Agency designer on Reviewly, 29 November 2026\n\n', "")],
        D: [("sub", '> "It caught a risky claim before the client ever saw the file."\\\nAgency designer on Reviewly, 29 November 2026\n\n', "")]}),
    ("a user quote's words changed", {
        N: [("sub", "before the client ever saw the file", "after the client saw the file")],
        D: [("sub", "before the client ever saw the file", "after the client saw the file")]}),
    ("a score changed (Moderate 3/5 to High 4/5)", {
        N: [("sub", "🗣️ Talk · 🟡 Moderate 3/5", "🗣️ Talk · 🔴 High 4/5")],
        D: [("sub", "🗣️ Talk · 🟡 Moderate 3/5", "🗣️ Talk · 🔴 High 4/5")]}),
    ("a score dropped (the Inkhaus item's Implement and High 4/5, which a flash writes at the end of the body, not on a line of its own)", {
        N: [("sub", "breaks. 🔧 Implement · 🔴 High 4/5.<br />", "breaks.<br />")],
        D: [("sub", "breaks. 🔧 Implement · 🔴 High 4/5.\\\n", "breaks.\\\n")]}),
    ("a What's for us callout's words changed", {
        N: [("sub", "Our answer has to say what the check leaves out.", "Our answer has to say what the check covers.")],
        D: [("sub", "Our answer has to say what the check leaves out.", "Our answer has to say what the check covers.")]}),
    ("a What's for us callout dropped", {
        N: [("cut", '<callout icon="" color="blue_bg">\n<b>What\'s for us.</b> A buyer', "<b>Brandsure moved")],
        D: [("cut", "| **What's for us.** A buyer", "**Brandsure moved")]}),
    ("a Talk tag turned Implement", {
        N: [("sub", "names no rule set. 🗣️ Talk", "names no rule set. 🔧 Implement")],
        D: [("sub", "names no rule set. 🗣️ Talk", "names no rule set. 🔧 Implement")]}),
    ("a section dropped (Where nobody is playing)", {
        N: [("cut", "## 🕳️ Where nobody is playing", "## 📊 Regulation watch")],
        D: [("cut", "## **🕳️ Where nobody is playing**", "## **📊 Regulation watch**")]}),
]

MONTHLY = [
    ("a Stories that built row dropped", {
        N: [("sub", '| 🧵 <b>Proof stored with each claim</b><br /><i><span color="gray">Sorrel opened its vault to agencies · 1 competitor: Sorrel</span></i> | 2 | Growing |\n', "")],
        D: [("sub", "| 🧵 **Proof stored with each claim**<br>*Sorrel opened its vault to agencies · 1 competitor: Sorrel* | 2 | Growing |\n", "")]}),
    ("a Who owns whom change dropped", {
        N: [("cut", "<b>Fernwood Advisory</b> · New owner", "<b>Shopform</b> · Renamed")],
        D: [("cut", "**Fernwood Advisory** · New owner", "**Shopform** · Renamed")]}),
    ("a Theme Watch item dropped", {
        N: [("cut", "<b>National coverage</b>", "<b>Not ours:")],
        D: [("cut", "**National coverage**", "**Not ours:")]}),
    ("a key learning's score changed (High 4/5 to Moderate 3/5)", {
        N: [("sub", "</b><br />🔧 Implement · 🔴 High 4/5", "</b><br />🔧 Implement · 🟡 Moderate 3/5")],
        D: [("sub", "**\\\n🔧 Implement · 🔴 High 4/5", "**\\\n🔧 Implement · 🟡 Moderate 3/5")]}),
    ("a key learning's score dropped (its whole meta line)", {
        N: [("sub", "</b><br />🔧 Implement · 🔴 High 4/5\n", "</b>\n")],
        D: [("sub", "**\\\n🔧 Implement · 🔴 High 4/5\n", "**\n")]}),
    ("a key learning's Implement tag turned Talk", {
        N: [("sub", "</b><br />🔧 Implement · 🟡 Moderate 3/5", "</b><br />🗣️ Talk · 🟡 Moderate 3/5")],
        D: [("sub", "**\\\n🔧 Implement · 🟡 Moderate 3/5", "**\\\n🗣️ Talk · 🟡 Moderate 3/5")]}),
    ("a Theme Watch Talk tag turned Implement", {
        N: [("sub", "🗣️ Talk · ⚪ Low threat 2", "🔧 Implement · ⚪ Low threat 2")],
        D: [("sub", "🗣️ Talk · ⚪ Low threat 2", "🔧 Implement · ⚪ Low threat 2")]}),
    ("a What's for us callout's words changed", {
        N: [("sub", "needs a sharper reason than accuracy alone", "needs no reason beyond accuracy")],
        D: [("sub", "needs a sharper reason than accuracy alone", "needs no reason beyond accuracy")]}),
    ("a What's for us callout dropped", {
        N: [("cut", '<callout icon="" color="blue_bg">\n<b>What\'s for us.</b> Coverage alone', "## 🌐 What changed")],
        D: [("cut", "| **What's for us.** Coverage alone", "---\n\n## **🌐 What changed")]}),
    ("a section dropped (Where the opportunity sits)", {
        N: [("cut", "## 💪 Where the opportunity sits", "## 🔍 Data-sufficiency note")],
        D: [("cut", "## **💪 Where the opportunity sits**", "## **🔍 Data-sufficiency note**")]}),
]

PROFILE = [
    ("an item dropped (What they actually do)", {
        N: [("cut", "<b>Check limited to four markets' rules</b>", "<b>Flags appear in live client work</b>")],
        D: [("cut", "**Check limited to four markets' rules**", "**Flags appear in live client work**")]}),
    ("an item's score changed (Low 2/5 to Moderate 3/5)", {
        N: [("sub", "🗣️ Talk · ⚪ Low 2/5", "🗣️ Talk · 🟡 Moderate 3/5")],
        D: [("sub", "🗣️ Talk · ⚪ Low 2/5", "🗣️ Talk · 🟡 Moderate 3/5")]}),
    ("an item's score dropped (its whole meta line)", {
        N: [("sub", '<i><span color="gray">🗣️ Talk · ⚪ Low 2/5</span></i>\n\n', "")],
        D: [("sub", "🗣️ Talk · ⚪ Low 2/5\n\n", "")]}),
    ("an item's Talk tag turned Implement", {
        N: [("sub", "🗣️ Talk · 🔴 High 4/5", "🔧 Implement · 🔴 High 4/5")],
        D: [("sub", "🗣️ Talk · 🔴 High 4/5", "🔧 Implement · 🔴 High 4/5")]}),
    ("a reality check verdict turned Implement", {
        N: [("sub", "Verdict: Talk, a claim inside", "Verdict: Implement, a claim inside")],
        D: [("sub", "Verdict: Talk, a claim inside", "Verdict: Implement, a claim inside")]}),
    ("a bet's evidence tag changed", {
        N: [("sub", "Shipped product, Hiring pattern · Adjacent", "Shipped product, Partnership · Adjacent")],
        D: [("sub", "Shipped product, Hiring pattern · Adjacent", "Shipped product, Partnership · Adjacent")]}),
    ("a Where we win item dropped", {
        N: [("cut", "<b>Proof behind each claim, not only a flag</b>", "<b>Every national rule set")],
        D: [("cut", "**Proof behind each claim, not only a flag** ", "**Every national rule set")]}),
    ("the Where we win callout dropped", {
        N: [("cut", '<callout icon="💚" color="green_bg">', '<callout icon="⚠️"')],
        D: [("cut", "| 💚 **Where we win**", "| ⚠️ **Do not fight here**")]}),
    ("a section dropped (Reality check)", {
        N: [("cut", "## 🤷 Reality check", "## 🗣️ What they claim")],
        D: [("cut", "## **🤷 Reality check**", "## **🗣️ What they claim**")]}),
]

# A planted fault in the Notion page properties: the Threat score select
# no longer matches the stored score.
FIELD_FAULT = ("the Threat score property changed (High 4 to Moderate 3)", '"Threat score": "🔴 High 4"', '"Threat score": "🟡 Moderate 3"')

OUTPUTS = [
    ("flash", "flash-report.md", {N: "flash-notion.md", D: "flash-doc.md"}, FLASH, False),
    ("monthly", "monthly-review.md", {N: "monthly-notion.md", D: "monthly-doc.md"}, MONTHLY, False),
    ("profile", "profile-inkhaus.md", {N: "profile-notion.md", D: "profile-doc.md"}, PROFILE, True),
]


def apply(text, edits, what):
    for e in edits:
        if e[0] == "sub":
            _, old, new = e
            if text.count(old) != 1:
                raise h.Fail(f"fixture drift: cannot plant '{what}', {old[:50]!r} stands {text.count(old)} times")
            text = text.replace(old, new)
        else:
            _, start, end = e
            if text.count(start) != 1:
                raise h.Fail(f"fixture drift: cannot plant '{what}', {start[:50]!r} stands {text.count(start)} times")
            i = text.index(start)
            j = text.find(end, i + len(start))
            if j < 0:
                raise h.Fail(f"fixture drift: cannot plant '{what}', {end[:50]!r} not found after {start[:30]!r}")
            text = text[:i] + text[j:]
    return text


def run(root):
    errors = []
    with h.Scratch(root) as s:
        fields_text = h.fixture(C4 + "profile-fields.json")
        fields = s.write("profile-fields.json", fields_text)
        for out, stored_name, renders, faults, profile in OUTPUTS:
            stored = s.write(stored_name, h.fixture(C4 + stored_name))
            extra = ["--fields", fields] if profile else []
            for layer in (N, D):
                label = "Notion" if layer == N else "Claude doc"
                good = h.fixture(C4 + renders[layer])
                res, outp = h.run_parity(root, stored, s.write(f"{out}-{layer}-good.md", good), extra)
                if res != "pass":
                    errors.append(f"{out} on {label}: the real-shape return does not pass parity ({res}): {h.short(outp, 500)}")
                for k, (what, by_layer) in enumerate(faults, 1):
                    bad = apply(good, by_layer[layer], what)
                    res, outp = h.run_parity(root, stored, s.write(f"{out}-{layer}-fault{k}.md", bad), extra)
                    if res != "fail":
                        errors.append(f"{out} on {label}: {what}, and parity does not fail ({res})"
                                      + (f": {h.short(outp, 200)}" if res == "error" else ""))
                if profile:
                    what, old, new = FIELD_FAULT
                    if fields_text.count(old) != 1:
                        raise h.Fail(f"fixture drift: cannot plant '{what}'")
                    badf = s.write(f"profile-fields-fault-{layer}.json", fields_text.replace(old, new))
                    res, outp = h.run_parity(root, stored, s.write(f"{out}-{layer}-fieldfault.md", good), ["--fields", badf])
                    if res != "fail":
                        errors.append(f"{out} on {label}: {what}, and parity does not fail ({res})"
                                      + (f": {h.short(outp, 200)}" if res == "error" else ""))
    return errors


if __name__ == "__main__":
    h.main(run)
