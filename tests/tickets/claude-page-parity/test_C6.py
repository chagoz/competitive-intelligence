"""C6: the parity check also fails a Claude page whose reader text differs
from the stored source.

Each case writes a copy of an example page, with one planted change to the
words a reader reads, to a temp folder outside <pr_root>, and runs the
parity check on it. The stored source is the repo's own
(docs/examples/groundline-weekly-digest.md, or
docs/examples/groundline-profiles/inkhaus.md). Sections, items and scores
stay; only text changes or goes, so a check that compares structure and
marks alone passes these copies and fails this test.

First the unmodified copies must pass, so the planted cases mean something:
the digest page copy with --view week-2026-11-30, and the profiles page copy
with --view inkhaus.

Elements are found by the text they hold (html.parser via harness), never by
class: an item is an <article> or an element with class "it" (as in C3); a
title is the innermost element inside an item whose text is the title; a
watch list row is the innermost element inside the view holding both the
competitor's name and the row's line. A text change edits the exact words
inside that element's markup and nothing else on the page (the rail of the
edition view keeps its copy of a lead pick title, as a page that got one
item wrong would).

Then each planted change must make the check fail (exit not 0, or no PASS):
Edition view week-2026-11-30 of the digest page:
 1. lead pick 2's body: "becoming the battleground" becomes "becoming the
    sideshow" (one changed word);
 2. lead pick 1's body: the sentence "It places claim checking at the point
    of creation, not after review." dropped;
 3. the Regulation watch signal's body: the sentence "No other regulation
    changed on paper this window." dropped;
 4. the Sorrel pulse item's body: "entering the German market" becomes
    "entering the French market";
 5. lead pick 3's title: "still with no date" becomes "still with a date";
 6. the This week in AI signal's title: "Inkhaus announced Claim Check"
    becomes "Inkhaus shipped Claim Check";
 7. the Sales point opportunity's title: "where claim checking lives"
    becomes "where claim checking ends";
 8. the Content angle opportunity "Get ahead on national ECGT coverage"
    removed (the innermost item holding that title);
 9. the watch list row for Sorrel removed.
Profile view inkhaus of the profiles page:
10. the Open questions line "When the beta opens, and whether a partner
    supplies the proof." removed (the innermost element whose text is that
    line);
11. the quote "design that is ready to publish": "publish" becomes "print";
12. the Claim Check announced item's body: "before it ever reaches review"
    becomes "before it ever reaches legal".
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
        raise h.Fail(f"cannot plant a change on {page}: {what} not found")
    return min(c, key=lambda n: n.end - n.start)


def holding(*phrases):
    return lambda n: all(p in n.text() for p in phrases)


def item_holding(*phrases):
    return lambda n: is_item(n) and all(p in n.text() for p in phrases)


def in_item_holding(*phrases):
    """An element inside an item (or the item itself) holding the phrases."""
    return lambda n: (is_item(n) or any(is_item(a) for a in n.ancestors())) and all(p in n.text() for p in phrases)


def text_is(line):
    return lambda n: n.text() == line


def edit(raw, n, old, new, page, what):
    """Replace the first `old` inside the markup of element n."""
    i = raw.find(old, n.start, n.end)
    if i < 0:
        raise h.Fail(f"cannot plant a change on {page}: {what}: {old!r} not found in its markup")
    return raw[:i] + new + raw[i + len(old):]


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
                          "so a planted change proves nothing:\n" + h.short(out, 400))
        if not os.path.isfile(profile):
            errors.append(f"{h.PROFILES_DIR}/{PROFILE}.md is missing, so the profile view cannot be checked")
        else:
            ok, out = h.parity(root, profile, s.write("profiles.html", praw), PROFILE)
            if not ok:
                errors.append(f"the unmodified copy of {ppage} does not pass parity --view {PROFILE}, "
                              "so a planted change proves nothing:\n" + h.short(out, 400))
        if errors:
            return errors

        doc = h.parse(draw)
        v = h.view(doc, h.EDITION_VIEW, dpage)
        cases = []

        n = innermost(v, item_holding("National coverage is becoming the battleground."), dpage, "lead pick 2")
        cases.append(("edition view with 'battleground' changed to 'sideshow' in lead pick 2's body",
                      edit(draw, n, "becoming the battleground", "becoming the sideshow", dpage, "pick 2 body")))
        n = innermost(v, item_holding("It places claim checking at the point of creation, not after review."), dpage, "lead pick 1")
        cases.append(("edition view with a sentence dropped from lead pick 1's body",
                      edit(draw, n, " It places claim checking at the point of creation, not after review.", "", dpage, "pick 1 body")))
        n = innermost(v, item_holding("No other regulation changed on paper this window."), dpage, "the Regulation watch signal")
        cases.append(("edition view with a sentence dropped from the Regulation watch signal's body",
                      edit(draw, n, " No other regulation changed on paper this window.", "", dpage, "regulation body")))
        n = innermost(v, item_holding("It mainly talked about entering the German market."), dpage, "the Sorrel pulse item")
        cases.append(("edition view with 'German' changed to 'French' in the Sorrel pulse item's body",
                      edit(draw, n, "entering the German market", "entering the French market", dpage, "Sorrel body")))
        n = innermost(v, in_item_holding("Brandsure keeps promising an ECGT module, still with no date"), dpage, "lead pick 3's title")
        cases.append(("edition view with lead pick 3's title changed ('no date' to 'a date')",
                      edit(draw, n, "still with no date", "still with a date", dpage, "pick 3 title")))
        n = innermost(v, in_item_holding("Inkhaus announced Claim Check on 24 November"), dpage, "the This week in AI signal's title")
        cases.append(("edition view with the This week in AI signal's title changed ('announced' to 'shipped')",
                      edit(draw, n, "Inkhaus announced Claim Check", "Inkhaus shipped Claim Check", dpage, "signal title")))
        n = innermost(v, in_item_holding("Own the argument on where claim checking lives"), dpage, "the Sales point opportunity's title")
        cases.append(("edition view with the Sales point opportunity's title changed ('lives' to 'ends')",
                      edit(draw, n, "where claim checking lives", "where claim checking ends", dpage, "opportunity title")))
        n = innermost(v, item_holding("Get ahead on national ECGT coverage"), dpage, "the Content angle opportunity")
        cases.append(("edition view without the Content angle opportunity 'Get ahead on national ECGT coverage'",
                      h.cut(draw, n)))
        n = innermost(v, holding("Sorrel", "Whether the German hire turns into a product or a market entry."), dpage,
                      "the Sorrel watch list row")
        cases.append(("edition view without the Sorrel watch list row", h.cut(draw, n)))

        for i, (what, text) in enumerate(cases, 1):
            if text == draw:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, digest, s.write(f"digest-{i}.html", text), h.EDITION_VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")

        pdoc = h.parse(praw)
        pv = h.view(pdoc, PROFILE, ppage)
        pcases = []
        n = innermost(pv, text_is("When the beta opens, and whether a partner supplies the proof."), ppage,
                      "the Open questions line")
        pcases.append(("profile view inkhaus without its Open questions line", h.cut(praw, n)))
        n = innermost(pv, holding("design that is ready to publish"), ppage, "the quote")
        pcases.append(("profile view inkhaus with its quote changed ('publish' to 'print')",
                       edit(praw, n, "ready to publish", "ready to print", ppage, "quote")))
        n = innermost(pv, item_holding("before it ever reaches review"), ppage, "the Claim Check announced item")
        pcases.append(("profile view inkhaus with 'review' changed to 'legal' in the Claim Check announced item's body",
                       edit(praw, n, "before it ever reaches review", "before it ever reaches legal", ppage, "item body")))
        for i, (what, text) in enumerate(pcases, len(cases) + 1):
            if text == praw:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, profile, s.write(f"profiles-{i}.html", text), PROFILE)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
