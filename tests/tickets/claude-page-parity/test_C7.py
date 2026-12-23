"""C7: the parity check fails a Claude page that adds reader text the stored
source does not hold.

Each case writes a copy of an example page, with one planted addition, to a
temp folder outside <pr_root>, and runs the parity check on it. The stored
source is the repo's own (docs/examples/groundline-weekly-digest.md, or
docs/examples/groundline-profiles/inkhaus.md). Nothing is dropped or
changed: every stored word, section, item, score and mark stays, and only
invented Groundline-style words are added, so a check that only asks
"is every stored thing on the page?" passes these copies and fails this
test.

First the unmodified copies must pass, so the planted cases mean something:
the digest page copy with --view week-2026-11-30, and the profiles page copy
with --view inkhaus.

Elements are found by the text they hold (html.parser via harness), as in
C3 and C6: an item is an <article> or an element with class "it"; a body
paragraph is the innermost element inside the view whose text holds the
named sentence; a watch list row is the innermost element holding both the
competitor's name and its line; an Open questions line is the innermost
element whose text is that line. A new sentence is inserted right after an
existing sentence inside that element's markup. A new item or row is a copy
of the exact markup of an existing one, with its title and text replaced by
invented words, inserted right after the original.

Then each planted addition must make the check fail (exit not 0, or no PASS):
Edition view week-2026-11-30 of the digest page:
 1. lead pick 1's body: "Pricing has not been announced." added after "It
    places claim checking at the point of creation, not after review.";
 2. the Sorrel pulse item's body: "It also opened a support desk in
    Munich." added after "It mainly talked about entering the German
    market.";
 3. the Sorrel pulse item's bullet: "A second role was posted in Austria."
    added after its line;
 4. a new This week in AI signal (copy of "Inkhaus announced Claim Check on
    24 November"): "Claimwise added AI claim summaries on 26 November",
    with an invented body;
 5. a new opportunity (copy of the Content angle "Get ahead on national
    ECGT coverage"): "Publish a buyer's guide to evidence vaults", with an
    invented body;
 6. a new watch list row (copy of the Inkhaus row): "LabelTrust" / "Whether
    retailers start building on the registry API.".
Profile view inkhaus of the profiles page:
 7. a new Open questions line (copy of the existing one): "Whether Claim
    Check will be priced per seat or per claim.";
 8. the Claim Check announced item's body: "A public beta is planned for
    the spring." added after "before it ever reaches review.";
 9. a new What changed item (copy of "Claim Check announced"): "Template
    library refreshed", with an invented body.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PROFILE = "inkhaus"


def is_item(n):
    return n.tag == "article" or "it" in n.classes()


def innermost(v, test, page, what):
    c = [n for n in v.iter() if n is not v and test(n)]
    if not c:
        raise h.Fail(f"cannot plant an addition on {page}: {what} not found")
    return min(c, key=lambda n: n.end - n.start)


def holding(*phrases):
    return lambda n: all(p in n.text() for p in phrases)


def item_holding(*phrases):
    return lambda n: is_item(n) and all(p in n.text() for p in phrases)


def text_is(line):
    return lambda n: n.text() == line


def add_after(raw, n, anchor, added, page, what):
    """Insert `added` right after the first `anchor` inside element n's markup."""
    i = raw.find(anchor, n.start, n.end)
    if i < 0:
        raise h.Fail(f"cannot plant an addition on {page}: {what}: {anchor!r} not found in its markup")
    j = i + len(anchor)
    return raw[:j] + added + raw[j:]


def copy_after(raw, n, swaps, page, what):
    """Copy element n's exact markup with each (old, new) swapped once, and
    insert the copy right after n."""
    block = raw[n.start:n.end]
    for old, new in swaps:
        if old not in block:
            raise h.Fail(f"cannot plant an addition on {page}: {what}: {old!r} not found in its markup")
        block = block.replace(old, new, 1)
    return raw[:n.end] + block + raw[n.end:]


def run(root):
    errors = []
    dpage, ppage = h.DIGEST_PAGE, h.PROFILES_PAGE
    draw = h.read(root, dpage)
    praw = h.read(root, ppage)
    digest = h.path(root, h.DIGEST)
    profile = h.path(root, f"{h.PROFILES_DIR}/{PROFILE}.md")

    with h.Scratch() as s:
        # Baselines: the unmodified copies pass.
        ok, out = h.parity(root, digest, s.write("digest.html", draw), h.EDITION_VIEW)
        if not ok:
            errors.append(f"the unmodified copy of {dpage} does not pass parity --view {h.EDITION_VIEW}, "
                          "so a planted addition proves nothing:\n" + h.short(out, 400))
        if not os.path.isfile(profile):
            errors.append(f"{h.PROFILES_DIR}/{PROFILE}.md is missing, so the profile view cannot be checked")
        else:
            ok, out = h.parity(root, profile, s.write("profiles.html", praw), PROFILE)
            if not ok:
                errors.append(f"the unmodified copy of {ppage} does not pass parity --view {PROFILE}, "
                              "so a planted addition proves nothing:\n" + h.short(out, 400))
        if errors:
            return errors

        doc = h.parse(draw)
        v = h.view(doc, h.EDITION_VIEW, dpage)
        cases = []

        s1 = "It places claim checking at the point of creation, not after review."
        n = innermost(v, holding(s1), dpage, "lead pick 1's body")
        cases.append(("edition view with a sentence added to lead pick 1's body",
                      add_after(draw, n, s1, " Pricing has not been announced.", dpage, "pick 1 body")))
        s2 = "It mainly talked about entering the German market."
        n = innermost(v, holding(s2), dpage, "the Sorrel pulse item's body")
        cases.append(("edition view with a sentence added to the Sorrel pulse item's body",
                      add_after(draw, n, s2, " It also opened a support desk in Munich.", dpage, "Sorrel body")))
        s3 = "It posted a Head of Legal Content role in Germany, with no product yet."
        n = innermost(v, holding(s3), dpage, "the Sorrel pulse bullet")
        cases.append(("edition view with a sentence added to the Sorrel pulse item's bullet",
                      add_after(draw, n, s3, " A second role was posted in Austria.", dpage, "Sorrel bullet")))
        n = innermost(v, item_holding("Inkhaus announced Claim Check on 24 November"), dpage,
                      "the This week in AI signal")
        cases.append(("edition view with a new This week in AI signal 'Claimwise added AI claim summaries'",
                      copy_after(draw, n, [
                          ("Inkhaus announced Claim Check on 24 November",
                           "Claimwise added AI claim summaries on 26 November"),
                          ("The AI assistant flags environmental claims as designers write. It launches early 2027. "
                           "Source: the company's press release, self-declared. It was the only AI launch this window.",
                           "Each checked claim now gets a short AI summary for reviewers. It is live for all plans. "
                           "Source: the company's release notes, self-declared.")],
                          dpage, "new signal")))
        n = innermost(v, item_holding("Get ahead on national ECGT coverage"), dpage, "the Content angle opportunity")
        cases.append(("edition view with a new opportunity 'Publish a buyer's guide to evidence vaults'",
                      copy_after(draw, n, [
                          ("Get ahead on national ECGT coverage", "Publish a buyer's guide to evidence vaults"),
                          ("Claimwise made multi-market coverage a shipped claim. A clear statement of our national "
                           "coverage is worth having before a buyer asks.",
                           "Sorrel leads with its evidence vault. A short guide on what proof a buyer should keep "
                           "would put our approach first.")],
                          dpage, "new opportunity")))
        n = innermost(v, holding("Inkhaus", "Any detail on the early 2027 launch."), dpage, "the Inkhaus watch list row")
        cases.append(("edition view with a new watch list row for LabelTrust",
                      copy_after(draw, n, [
                          ("Inkhaus", "LabelTrust"),
                          ("Any detail on the early 2027 launch.", "Whether retailers start building on the registry API.")],
                          dpage, "new watch list row")))

        for i, (what, text) in enumerate(cases, 1):
            if text == draw:
                errors.append(f"case {i} ({what}): the planted addition did not change the page")
                continue
            ok, out = h.parity(root, digest, s.write(f"digest-{i}.html", text), h.EDITION_VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")

        pdoc = h.parse(praw)
        pv = h.view(pdoc, PROFILE, ppage)
        pcases = []
        oq = "When the beta opens, and whether a partner supplies the proof."
        n = innermost(pv, text_is(oq), ppage, "the Open questions line")
        pcases.append(("profile view inkhaus with a new Open questions line",
                       copy_after(praw, n, [(oq, "Whether Claim Check will be priced per seat or per claim.")],
                                  ppage, "new Open questions line")))
        b = "It puts the check where the claim is written, before it ever reaches review."
        n = innermost(pv, holding(b), ppage, "the Claim Check announced item's body")
        pcases.append(("profile view inkhaus with a sentence added to the Claim Check announced item's body",
                       add_after(praw, n, b, " A public beta is planned for the spring.", ppage, "item body")))
        n = innermost(pv, item_holding("Claim Check announced", "before it ever reaches review"), ppage,
                      "the Claim Check announced item")
        pcases.append(("profile view inkhaus with a new What changed item 'Template library refreshed'",
                       copy_after(praw, n, [
                           ("Claim Check announced", "Template library refreshed"),
                           ("An AI assistant that flags environmental claims while designers type. Launch early 2027. "
                            "It puts the check where the claim is written, before it ever reaches review.",
                            "Forty packaging templates were redrawn with space for a claim note. No checking is "
                            "built in.")],
                           ppage, "new item")))
        for i, (what, text) in enumerate(pcases, len(cases) + 1):
            if text == praw:
                errors.append(f"case {i} ({what}): the planted addition did not change the page")
                continue
            ok, out = h.parity(root, profile, s.write(f"profiles-{i}.html", text), PROFILE)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
