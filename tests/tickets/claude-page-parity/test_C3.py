"""C3: the parity check still fails a Claude page that drops or changes
content.

Each case writes a copy of an example page, with one planted change, to a
temp folder outside <pr_root>, and runs the parity check on it. The stored
source is the repo's own (docs/examples/groundline-weekly-digest.md, or
docs/examples/groundline-profiles/inkhaus.md).

First the unmodified copies must pass, so the planted cases mean something:
the digest page copy with --view week-2026-11-30, and the profiles page copy
with --view inkhaus.

Then each planted change must make the check fail (exit not 0, or no PASS):
Edition view week-2026-11-30 of the digest page:
 1. remove the whole section titled Regulation watch (the innermost element
    that is a <section> or has class "sec", inside the view, holding
    "Regulation watch" and "ECGT drove the whole week");
 2. remove the item "Claimwise shipped 12 national ECGT transpositions" (the
    innermost <article> or class "it" element holding that text);
 3. remove the Competitor pulse item for Cyclometric (the innermost
    <article> or class "it" element holding "Cyclometric was active");
 4. change the first "High threat 5" in the view to "High threat 3";
 5. change the first "Low threat 2" in the view to "Low threat 1";
 6. swap the first Talk mark in the view for Implement: in the innermost
    element whose own text is "Talk", "Talk" becomes "Implement" and "talk"
    becomes "implement" (icon references and classes too), and the Talk
    emoji becomes the Implement emoji;
 7. the same swap of the first Implement mark for Talk.
Profile view inkhaus of the profiles page:
 8. remove the whole section titled What they actually do (innermost
    <section> or class "sec" element inside the view holding that title);
 9. change the first "High threat 5" inside a section of the view (not the
    profile's header) to "High threat 3".
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PROFILE = "inkhaus"


def innermost(v, test, page, what):
    c = [n for n in v.iter() if n is not v and test(n)]
    if not c:
        raise h.Fail(f"cannot plant a change on {page}: {what} not found")
    return min(c, key=lambda n: n.end - n.start)


def section_with(v, *words):
    return lambda n: (n.tag == "section" or "sec" in n.classes()) and all(w in n.text() for w in words)


def item_with(phrase):
    return lambda n: (n.tag == "article" or "it" in n.classes()) and phrase in n.text()


def replace_in(raw, start, end, old, new, page, what):
    i = raw.find(old, start, end)
    if i < 0:
        raise h.Fail(f"cannot plant a change on {page}: {what}: {old!r} not found")
    return raw[:i] + new + raw[i + len(old):]


def swap_mark(raw, v, frm, to, page):
    n = next((n for n in v.iter() if n is not v and n.own_text() == frm), None)
    if n is None:
        raise h.Fail(f"cannot plant a change on {page}: no element whose own text is {frm!r}")
    emo = {"Talk": "\U0001F5E3", "Implement": "\U0001F527"}
    seg = raw[n.start:n.end]
    seg = seg.replace(frm, to).replace(frm.lower(), to.lower()).replace(emo[frm], emo[to])
    return raw[:n.start] + seg + raw[n.end:]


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
        n = innermost(v, section_with(v, "Regulation watch", "ECGT drove the whole week"), dpage, "the Regulation watch section")
        cases.append(("edition view without its Regulation watch section", h.cut(draw, n)))
        n = innermost(v, item_with("Claimwise shipped 12 national ECGT transpositions"), dpage, "the Claimwise item")
        cases.append(("edition view without the item 'Claimwise shipped 12 national ECGT transpositions'", h.cut(draw, n)))
        n = innermost(v, item_with("Cyclometric was active"), dpage, "the Cyclometric pulse item")
        cases.append(("edition view without the Cyclometric pulse item", h.cut(draw, n)))
        cases.append(("edition view with 'High threat 5' changed to 'High threat 3'",
                      replace_in(draw, v.start, v.end, "High threat 5", "High threat 3", dpage, "score")))
        cases.append(("edition view with 'Low threat 2' changed to 'Low threat 1'",
                      replace_in(draw, v.start, v.end, "Low threat 2", "Low threat 1", dpage, "score")))
        cases.append(("edition view with its first Talk mark swapped for Implement", swap_mark(draw, v, "Talk", "Implement", dpage)))
        cases.append(("edition view with its first Implement mark swapped for Talk", swap_mark(draw, v, "Implement", "Talk", dpage)))
        for i, (what, text) in enumerate(cases, 1):
            if text == draw:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, digest, s.write(f"digest-{i}.html", text), h.EDITION_VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on a {what}; it must fail")

        pdoc = h.parse(praw)
        pv = h.view(pdoc, PROFILE, ppage)
        pcases = []
        n = innermost(pv, section_with(pv, "What they actually do"), ppage, "the What they actually do section")
        pcases.append(("profile view inkhaus without its What they actually do section", h.cut(praw, n)))
        psec = min((n.start for n in pv.iter() if n is not pv and (n.tag == "section" or "sec" in n.classes())),
                   default=None)
        if psec is None:
            raise h.Fail(f"cannot plant a change on {ppage}: profile view {PROFILE} has no section")
        pcases.append(("profile view inkhaus with a section's 'High threat 5' changed to 'High threat 3'",
                       replace_in(praw, psec, pv.end, "High threat 5", "High threat 3", ppage, "score")))
        for i, (what, text) in enumerate(pcases, len(cases) + 1):
            ok, out = h.parity(root, profile, s.write(f"profiles-{i}.html", text), PROFILE)
            if ok:
                errors.append(f"case {i}: parity passes on a {what}; it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
