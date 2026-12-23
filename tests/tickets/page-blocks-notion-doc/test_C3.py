"""C3: the word-by-word page check (digest_check.py parity, --rendered)
reads the five blocks back on Notion and on a Claude doc, so a dropped row,
quote or score fails.

Fixtures beside this test (invented Groundline world), each a stored
edition and its correct render on each read layer, drawn per the agreed
mapping (templates/read-layer-adapters.md pieces only):
  flash-report.md      a flash report holding What users actually say
  flash-notion.md      its Notion page, as the Notion API returns it
  flash-doc.md         its Claude doc, exported as Markdown
  monthly-review.md    a monthly review holding Stories that built, Who
                       owns whom and the Theme Watch matrix
  monthly-notion.md, monthly-doc.md
  profile-sorrel.md    a competitor profile holding a Bets reading
  profile-notion.md, profile-doc.md
  profile-fields.json  the profile's fields as page properties, passed with
                       --fields on both layers (a doc has no field form yet)

Each parity run is, from <pr_root>, on copies in a temp folder outside it:
  python3 -I -B skills/weekly-digest/digest_check.py parity <stored>
      --rendered <render> [--fields profile-fields.json]
A pass is exit 0 with a PASS line; a fail is exit 1 with a FAIL line.

Checks:
 1. each of the six correct renders passes;
 2. each planted change below, on each layer, fails. Flash (What users
    actually say): a quote dropped, a quote's words changed, its where-said
    line dropped, a whole item dropped, a summary sentence dropped, an item
    title changed, a source line dropped. Monthly: a Stories that built row
    dropped, its signal count changed, its status changed, a competitor
    dropped from it, its latest step changed; a Who owns whom row dropped,
    its status word changed, its date changed; a Theme Watch item dropped,
    its score changed, a Talk tag turned Implement, an Implement tag
    dropped, the New signal tag dropped, the quiet line dropped, a quiet
    theme dropped from it, a reading changed, the gap line dropped, its
    Since last cycle word changed (Heating to Cooling); a Who owns whom
    note's source link dropped; two Theme Watch items swapped; two Stories
    that built rows swapped.
    Profile (Bets reading): a bet dropped, its distance changed, one of its
    evidence tags dropped, its What it means for us callout dropped or its
    words changed, its conviction changed, a How we know pair dropped, its
    Read date changed, the two bets swapped.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

N, D = "notion", "doc"

# An edit is ("sub", old, new): old must stand exactly once; ("cut",
# start, end): the text from start up to, not including, end (start once,
# end after it); or ("swap", a, b, end): the part from a up to b and the
# part from b up to end (None: the end of the text) change places (a and b
# once, b after a, end after b).
FLASH = [
    ("the first quote dropped", {
        N: [("sub", '> "The audit log settled a dispute with our legal team in one afternoon."<br>Brand manager on Reviewly, 28 November 2026\n', "")],
        D: [("sub", '> "The audit log settled a dispute with our legal team in one afternoon."\\\n> Brand manager on Reviewly, 28 November 2026\n\n', "")]}),
    ("the first quote's words changed", {
        N: [("sub", "in one afternoon.", "in one week.")], D: [("sub", "in one afternoon.", "in one week.")]}),
    ("the first quote's where-said line dropped", {
        N: [("sub", "<br>Brand manager on Reviewly, 28 November 2026", "")],
        D: [("sub", "\\\n> Brand manager on Reviewly, 28 November 2026", "")]}),
    ("the Claimwise item dropped", {
        N: [("cut", "**Claimwise: reviewers", "**Shopform: shop owners")],
        D: [("cut", "**Claimwise: reviewers", "**Shopform: shop owners")]}),
    ("a summary sentence dropped", {
        N: [("sub", " Three of them say setup took more than a month.", "")],
        D: [("sub", " Three of them say setup took more than a month.", "")]}),
    ("an item title changed", {
        N: [("sub", "find setup slow", "find setup fast")], D: [("sub", "find setup slow", "find setup fast")]}),
    ("a source line dropped", {
        N: [("sub", '<span color="gray">*[Independent] 🟠 Reported, [Shopform app store reviews](https://apps.example/shopform), 2 December 2026.*</span>\n', "")],
        D: [("sub", "*[Independent] 🟠 Reported, [Shopform app store reviews](https://apps.example/shopform), 2 December 2026.*\n", "")]}),
]

MONTHLY = [
    ("the first Stories that built row dropped", {
        N: [("cut", "<tr>\n<td>🧵 **Claim checks", "<tr>\n<td>🧵 **Audit logs")],
        D: [("cut", "| 🧵 **Claim checks", "| 🧵 **Audit logs")]}),
    ("a story's signal count changed", {
        N: [("sub", "<td>3</td>", "<td>4</td>")], D: [("sub", "| 3 | Growing |", "| 4 | Growing |")]}),
    ("a story's status changed", {
        N: [("sub", "<td>3</td>\n<td>Growing</td>", "<td>3</td>\n<td>Quiet</td>")],
        D: [("sub", "| 3 | Growing |", "| 3 | Quiet |")]}),
    ("a competitor dropped from a story", {
        N: [("sub", "2 competitors: Brandsure, Claimwise", "2 competitors: Claimwise")],
        D: [("sub", "2 competitors: Brandsure, Claimwise", "2 competitors: Claimwise")]}),
    ("a story's latest step changed", {
        N: [("sub", "transpositions live in product", "transpositions in beta")],
        D: [("sub", "transpositions live in product", "transpositions in beta")]}),
    ("the first Who owns whom row dropped", {
        N: [("cut", "**Fernwood Advisory**", "**Shopform** · Renamed")],
        D: [("cut", "**Fernwood Advisory**", "**Shopform** · Renamed")]}),
    ("a Who owns whom status word changed", {
        N: [("sub", "**Fernwood Advisory** · New owner", "**Fernwood Advisory** · Bought")],
        D: [("sub", "**Fernwood Advisory** · New owner", "**Fernwood Advisory** · Bought")]}),
    ("a Who owns whom date changed", {
        N: [("sub", "on 12 November 2026", "on 14 November 2026")], D: [("sub", "on 12 November 2026", "on 14 November 2026")]}),
    ("a Theme Watch item dropped", {
        N: [("cut", "**Claim checking**", "**National coverage**")],
        D: [("cut", "**Claim checking**", "**National coverage**")]}),
    ("a Theme Watch score changed", {
        N: [("sub", "High threat 4", "High threat 5")], D: [("sub", "High threat 4", "High threat 5")]}),
    ("a Theme Watch Talk tag turned Implement", {
        N: [("sub", "🗣️ Talk · ⚪ Low threat 2", "🔧 Implement · ⚪ Low threat 2")],
        D: [("sub", "🗣️ Talk · ⚪ Low threat 2", "🔧 Implement · ⚪ Low threat 2")]}),
    ("a Theme Watch Implement tag dropped", {
        N: [("sub", "🔧 Implement · 🔴 High threat 4", "🔴 High threat 4")],
        D: [("sub", "🔧 Implement · 🔴 High threat 4", "🔴 High threat 4")]}),
    ("a Theme Watch New signal tag dropped", {
        N: [("sub", " · New signal", "")], D: [("sub", " · New signal", "")]}),
    ("the quiet themes' line dropped", {
        N: [("sub", '<span color="gray">*Quiet this cycle: Evidence trail, Pricing.*</span>\n', "")],
        D: [("sub", "*Quiet this cycle: Evidence trail, Pricing.*\n\n", "")]}),
    ("a quiet theme dropped from the quiet line", {
        N: [("sub", "Quiet this cycle: Evidence trail, Pricing.", "Quiet this cycle: Pricing.")],
        D: [("sub", "Quiet this cycle: Evidence trail, Pricing.", "Quiet this cycle: Pricing.")]}),
    ("a Theme Watch reading changed", {
        N: [("sub", "becoming a baseline", "becoming a differentiator")],
        D: [("sub", "becoming a baseline", "becoming a differentiator")]}),
    ("the Theme Watch gap line dropped", {
        N: [("sub", '<span color="gray">*Not scanned, the Shopform changelog could not be read: Approval workflow.*</span>\n', "")],
        D: [("sub", "*Not scanned, the Shopform changelog could not be read: Approval workflow.*\n\n", "")]}),
    ("a Theme Watch Since last cycle word changed (Heating to Cooling)", {
        N: [("sub", "Since last cycle: Heating", "Since last cycle: Cooling")],
        D: [("sub", "Since last cycle: Heating", "Since last cycle: Cooling")]}),
    ("the source link dropped from a Who owns whom note", {
        N: [("sub", ", [Brandsure press release](https://brandsure.example/news/fernwood-advisory).", ".")],
        D: [("sub", ", [Brandsure press release](https://brandsure.example/news/fernwood-advisory).", ".")]}),
    ("two Theme Watch items swapped", {
        N: [("swap", "**Claim checking**", "**National coverage**", "**Not ours:")],
        D: [("swap", "**Claim checking**", "**National coverage**", "**Not ours:")]}),
    ("two Stories that built rows swapped", {
        N: [("swap", "<tr>\n<td>🧵 **Claim checks", "<tr>\n<td>🧵 **Audit logs", "</table>")],
        D: [("swap", "| 🧵 **Claim checks", "| 🧵 **Audit logs", "\n**Who owns whom**")]}),
]

PROFILE = [
    ("the first bet dropped", {
        N: [("cut", "**They are betting that buyers", "**They are betting on the German")],
        D: [("cut", "**They are betting that buyers", "**They are betting on the German")]}),
    ("a bet's distance changed", {
        N: [("sub", "Hiring pattern · On our path", "Hiring pattern · Adjacent")],
        D: [("sub", "Hiring pattern · On our path", "Hiring pattern · Adjacent")]}),
    ("one of a bet's evidence tags dropped", {
        N: [("sub", "Shipped product, Hiring pattern ·", "Shipped product ·")],
        D: [("sub", "Shipped product, Hiring pattern ·", "Shipped product ·")]}),
    ("a What it means for us callout dropped", {
        N: [("cut", '<callout icon color="blue_bg">\n\t**What it means for us**<br>On our path', '<span color="gray">*Read 2026-11-28*</span>\n**They are betting on')],
        D: [("cut", "| **What it means for us**<br>On our path", "*Read 2026-11-28*\n\n**They are betting on")]}),
    ("a What it means for us callout's words changed", {
        N: [("sub", "the same buyer reason", "the same budget line")],
        D: [("sub", "the same buyer reason", "the same budget line")]}),
    ("a bet's conviction changed", {
        N: [("sub", "High: the audit log", "Low: the audit log")], D: [("sub", "High: the audit log", "Low: the audit log")]}),
    ("a How we know pair dropped", {
        N: [("sub", "**How we know**<br>It posted a second legal content role in Germany in November.\n<p />\n", "")],
        D: [("sub", "**How we know**\\\nIt posted a second legal content role in Germany in November.\n\n", "")]}),
    ("a bet's Read date changed", {
        N: [("sub", '</callout>\n<span color="gray">*Read 2026-11-28*</span>\n**They are betting on', '</callout>\n<span color="gray">*Read 2026-11-20*</span>\n**They are betting on')],
        D: [("sub", "*Read 2026-11-28*\n\n**They are betting on", "*Read 2026-11-20*\n\n**They are betting on")]}),
    ("the two bets swapped", {
        N: [("swap", "**They are betting that buyers", "**They are betting on the German", None)],
        D: [("swap", "**They are betting that buyers", "**They are betting on the German", None)]}),
]

OUTPUTS = [
    ("flash", "flash-report.md", {N: "flash-notion.md", D: "flash-doc.md"}, FLASH, False),
    ("monthly", "monthly-review.md", {N: "monthly-notion.md", D: "monthly-doc.md"}, MONTHLY, False),
    ("profile", "profile-sorrel.md", {N: "profile-notion.md", D: "profile-doc.md"}, PROFILE, True),
]


def apply(text, edits, what):
    for e in edits:
        if e[0] == "sub":
            _, old, new = e
            if text.count(old) != 1:
                raise h.Fail(f"fixture drift: cannot plant '{what}', {old[:50]!r} stands {text.count(old)} times")
            text = text.replace(old, new)
        elif e[0] == "swap":
            _, a, b, end = e
            if text.count(a) != 1 or text.count(b) != 1 or text.index(b) < text.index(a):
                raise h.Fail(f"fixture drift: cannot plant '{what}', {a[:30]!r} then {b[:30]!r} do not each stand once in order")
            i, j = text.index(a), text.index(b)
            k = len(text) if end is None else text.find(end, j + len(b))
            if k < 0:
                raise h.Fail(f"fixture drift: cannot plant '{what}', {end[:30]!r} not found after {b[:30]!r}")
            first, second = text[i:j], text[j:k]
            if not second.endswith("\n"):
                raise h.Fail(f"fixture drift: cannot plant '{what}', the second part does not end a line")
            text = text[:i] + second + first + text[k:]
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
        fields = s.write("profile-fields.json", h.fixture("profile-fields.json"))
        for out, stored_name, renders, faults, profile in OUTPUTS:
            stored = s.write(stored_name, h.fixture(stored_name))
            extra = ["--fields", fields] if profile else []
            for layer in (N, D):
                label = "Notion" if layer == N else "Claude doc"
                good = h.fixture(renders[layer])
                res, outp = h.run_parity(root, stored, s.write(f"{out}-{layer}-good.md", good), extra)
                if res != "pass":
                    errors.append(f"{out} on {label}: the correct render does not pass parity ({res}): {h.short(outp, 400)}")
                for k, (what, by_layer) in enumerate(faults, 1):
                    bad = apply(good, by_layer[layer], what)
                    res, outp = h.run_parity(root, stored, s.write(f"{out}-{layer}-fault{k}.md", bad), extra)
                    if res != "fail":
                        errors.append(f"{out} on {label}: {what}, and parity does not fail ({res})"
                                      + (f": {h.short(outp, 200)}" if res == "error" else ""))
    return errors


if __name__ == "__main__":
    h.main(run)
