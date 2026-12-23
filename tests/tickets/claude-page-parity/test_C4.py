"""C4: what readers see on the three example pages is unchanged by the build.

Precondition: C1 holds (the parity check passes on the example digest page
for week-2026-11-30). Without it the ticket is not built, and this test
fails, so it fails first like every test of the ticket.

Then, for each example page, the stored page's visible text is read as
harness.visible_text says (script, style and svg content and comments
dropped, every tag a word break, entities decoded, whitespace collapsed,
hidden views kept, a plugin version N.N.N read as vX so a version bump is
not a content change) and its sha256 must equal the fingerprint taken from
main when these tests were written (the pages as they were before the
build). A deliberate change to what the example pages say must come with a
corrected test.

Correction (C8, approved by the owner): the profiles page must now show the
stored Dated date of a point whose source has no link (before, only linked
sources showed it, in a tooltip). That is a deliberate visible change, so
the profiles page may differ from its fingerprint by exactly those added
dates and nothing else. The rule: if the page's text does not match the
fingerprint as it is, then for every profile view and every stored point of
docs/examples/groundline-profiles/<view key>.md that holds a Dated part and
an unlinked source, the point's source line is located as C8 locates it
(harness.point_on_page); in that source line's visible text one occurrence
of the stored date (any form harness.date_pattern reads, not a "Read"
date), with an optional "Dated"/"Dated:" label, an optional bracket pair and
one optional separator before it (· • | , ; : – — -), is removed. The page's
visible text with only those source lines so reduced must then hash to the
old fingerprint. Any other change (a date added elsewhere, on a linked
source's line outside its old tooltip, or any other word) still fails. The
digest and stories fingerprints are unchanged.

Correction (page-block-forms, approved by the owner): that ticket adds a
Bets reading section to the claimwise view of the profiles page and words
two decision titles with the word "threat". So, on top of the date rule,
before it: the section <section id="claimwise--bets-reading"> inside the
claimwise view, whose visible text must hash to BETS_SECTION (its eyebrow
Bets reading, its subtitle and its one item exactly as approved), and the
claimwise rail link <a data-to="claimwise--bets-reading">Bets reading</a>
are removed from the page, each only if present and found once; then, after
the date rule, one occurrence each of "Claimwise stays at High threat 4" and
"Threat raised from Low threat 2 to High threat 5" in the reduced visible
text is mapped back to "Claimwise stays at High 4" and "Threat raised from
Low 2 to High 5". The result must hash to the old fingerprint. A Bets
reading section with other words, a rail link with other text, a second
such section or link, any other rewording, or any other change still fails.
Story icons (svg) need no rule: visible text drops svg content.

Correction (unconfirmed-rows-grouped, approved by the owner 13 Dec): that
ticket groups the Unconfirmed rows under Other competitors of the digest
page, so the row "Fernwood Advisory | Unconfirmed | Its blog could not be
read, so quiet is not confirmed." became "Fernwood Advisory, Shopform |
Unconfirmed | Their sites could not be read, so quiet is not confirmed.".
So, if the digest page's text does not match the fingerprint as it is, the
grouped row's visible text (GROUPED_ROW) must occur exactly once, and that
one occurrence is mapped back to the old row's visible text (UNGROUPED_ROW).
The result must hash to the old fingerprint. Other names or wording in the
row, a second such row, or any other change on the page still fails.

Correction (header-claude-menu, approved by the owner 15 Dec 2026): that
ticket removes the header's Download PDF icon and share menu from every
page, since Claude's own ••• menu next to the page name holds Share and
Export. The header's visible text loses the Download PDF tooltip and the
menu's Send by email, Post to Slack and Copy the page text. So, on each of
the three pages, if its text does not match as it is, and before the other
corrections: the page must hold exactly one header (`.hdr`); when the
header's visible text holds none of those four labels, it must hold "Copy
link" exactly once, and that one occurrence is mapped back to "Download PDF
Copy link Send by email Post to Slack Copy the page text" (the old header's
order) in the page's visible text. The result, after the other corrections,
must hash to the old fingerprint. Any other change in the header (a word
added, dropped or moved, a second Copy link, Copy link removed) or on the
page still fails.
Correction (every-row-talk-implement, approved by the owner): rule
rules/analysis-rules.md section 2.5 now gives every signal a Talk or
Implement mark, corporate events included, and words the unscored event as
a company change. On the digest page the Cyclometric pulse entry gains a
Talk mark on its meta line and its bullet opens "Company change, no threat
score:" (was "Corporate event, not scored:"); on the profiles page the
Cyclometric item ends "Talk: announced, not yet working. Company change, no
threat score." (was "Corporate event, not scored."). So, on those two pages,
after the other text corrections: the new visible text (TALK_DIGEST_NEW,
TALK_PROFILES_NEW, pinned in the test with the words around it) is mapped
back to the old (TALK_DIGEST_OLD, TALK_PROFILES_OLD) when it occurs, only if
it occurs exactly once. The result must hash to the old fingerprint. A
second such passage, other words, a mark on another entry or any other
change still fails.
Exit 0 pass, 1 fail.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EXPECTED = {
    h.DIGEST_PAGE: "05f0601578d9528541980fe83e49e1ee079d64386df878fdca28f0af80fbfb21",
    h.PROFILES_PAGE: "c299120d67ad96b7c118e0767ae6e3f38b2036004468e5a649d4b28e42fac7ee",
    h.STORIES_PAGE: "bc392aa4fd962452fd628b9b6b9aa1c04a6c131f421113369e8a929260997ced",
}

# page-block-forms correction: the approved Bets reading section and its rail link.
BETS_VIEW = "claimwise"
BETS_ID = "claimwise--bets-reading"
BETS_SECTION = "483f4967ed13cbb104fa3eea9783db9ff6b3610e34fab756add4de53e1038dda"
BETS_LINK_TEXT = "Bets reading"
REWORDED = [  # (page-block-forms text, text before it)
    ("Claimwise stays at High threat 4", "Claimwise stays at High 4"),
    ("Threat raised from Low threat 2 to High threat 5", "Threat raised from Low 2 to High 5"),
]

# unconfirmed-rows-grouped correction: the approved grouped Unconfirmed row.
GROUPED_ROW = ("Fernwood Advisory , Shopform Unconfirmed "
               "Their sites could not be read, so quiet is not confirmed.")
UNGROUPED_ROW = ("Fernwood Advisory Unconfirmed "
                 "Its blog could not be read, so quiet is not confirmed.")


# every-row-talk-implement correction: the approved Talk mark and wording of
# the Cyclometric corporate event, (new visible text, old visible text).
TALK_DIGEST_NEW = ("Cyclometric Talk Cyclometric was active in this window. It mainly talked about "
                   "packaging claims. Company change, no threat score: on 26 November")
TALK_DIGEST_OLD = ("Cyclometric Cyclometric was active in this window. It mainly talked about "
                   "packaging claims. Corporate event, not scored: on 26 November")
TALK_PROFILES_NEW = ("from Cyclometric LCA results on packaging. Talk: announced, not yet working. "
                     "Company change, no threat score. Read 30 Nov 2026")
TALK_PROFILES_OLD = ("from Cyclometric LCA results on packaging. Corporate event, not scored. "
                     "Read 30 Nov 2026")


def talk_mapped_back(text, new, old):
    """Map the approved every-row-talk-implement text back to the old text,
    only if it occurs at most once. Returns (text, problems)."""
    n = text.count(new)
    if n > 1:
        return text, [f"the approved Talk-marked Cyclometric text occurs {n} times (at most one expected)"]
    return h.norm(text.replace(new, old, 1)), []


def sha(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def without_bets_reading(raw):
    """Remove the approved Bets reading section and its rail link from the
    claimwise view, each only if present once and exactly as approved.
    Returns (raw, problems)."""
    doc = h.parse(raw)
    try:
        v = h.view(doc, BETS_VIEW, h.PROFILES_PAGE)
    except h.Fail:
        return raw, []
    secs = [n for n in doc.iter() if n.tag == "section" and n.attrs.get("id") == BETS_ID]
    links = [n for n in doc.iter() if n.tag == "a" and n.attrs.get("data-to") == BETS_ID]
    problems, cuts = [], []
    if len(secs) > 1 or len(links) > 1:
        problems.append(f"{len(secs)} sections id={BETS_ID} and {len(links)} rail links to it (at most one each)")
        return raw, problems
    for n in secs:
        if not h.inside(n, v):
            problems.append(f"section id={BETS_ID} is not inside the {BETS_VIEW} view")
        elif sha(h.visible_text(raw[n.start:n.end])) != BETS_SECTION:
            problems.append(f"section id={BETS_ID} does not hold the approved Bets reading text")
        else:
            cuts.append(n)
    for n in links:
        if not h.inside(n, v):
            problems.append(f"rail link to {BETS_ID} is not inside the {BETS_VIEW} view")
        elif h.visible_text(raw[n.start:n.end]) != BETS_LINK_TEXT:
            problems.append(f"rail link to {BETS_ID} does not read {BETS_LINK_TEXT!r}")
        else:
            cuts.append(n)
    for n in sorted(cuts, key=lambda n: n.start, reverse=True):
        raw = raw[:n.start] + " " + raw[n.end:]
    return raw, problems


def reworded_back(text):
    for new, old in REWORDED:
        text = text.replace(new, old, 1)
    return h.norm(text)


def strip_added_date(text, d):
    """Remove one shown occurrence of date d (not a Read date), with an
    optional Dated label, bracket pair and one separator before it."""
    pat = (r"(?i)(?:\s*[·•|,;:–—-])?\s*\(?\s*(?:Dated:?\s+)?(" + h.date_pattern(d) + r")\s*\)?")
    for m in re.finditer(pat, text):
        if re.search(r"(?i)\bRead:?\s*$", text[:m.start(1)]):
            continue
        return h.norm(text[:m.start()] + " " + text[m.end():])
    return text


def profiles_text_without_added_dates(root, raw):
    doc = h.parse(raw)
    slots = []
    for k in h.profile_keys(doc):
        rel = f"{h.PROFILES_DIR}/{k}.md"
        if not os.path.isfile(h.path(root, rel)):
            continue
        v = h.view(doc, k, h.PROFILES_PAGE)
        for p in h.dated_points(h.read(root, rel)):
            if p["linked"]:
                continue
            try:
                _, line = h.point_on_page(v, p, h.PROFILES_PAGE)
            except h.Fail:
                continue
            slots.append((line, p["date"]))
    slots.sort(key=lambda s: s[0].start, reverse=True)
    out, fills, last = raw, {}, None
    for i, (line, d) in enumerate(slots):
        if last is not None and line.end > last:
            continue  # overlapping source lines: leave the later one as it is
        token = f"CPPSLOT{i}X"
        fills[token] = strip_added_date(h.visible_text(raw[line.start:line.end]), d)
        out = out[:line.start] + " " + token + " " + out[line.end:]
        last = line.start
    t = h.visible_text(out)
    for token, text in fills.items():
        t = t.replace(token, text)
    return h.norm(t)


def digest_ungrouped(raw):
    """Map the approved grouped Unconfirmed row back to the old row, only if
    it occurs exactly once. Returns (text, problems)."""
    t = h.visible_text(raw)
    n = t.count(GROUPED_ROW)
    if n != 1:
        return t, [f"the approved grouped Unconfirmed row occurs {n} times (exactly one expected)"]
    return t.replace(GROUPED_ROW, UNGROUPED_ROW, 1), []


# header-claude-menu correction: the header's removed labels, in their old order.
HEADER_REMOVED = ["Download PDF", "Send by email", "Post to Slack", "Copy the page text"]
HEADER_KEPT = "Copy link"
HEADER_OLD = "Download PDF Copy link Send by email Post to Slack Copy the page text"
HEADER_TOKEN = "CPPHEADERX"


def header_mapped_back(raw):
    """Replace the page's one header by a token and return (raw, old header
    text or None, problems). The old header text is the header's visible
    text with its one Copy link mapped back to the removed labels around it;
    None when the header still shows a removed label (nothing to map)."""
    doc = h.parse(raw)
    hdrs = [n for n in doc.iter() if "hdr" in n.classes()]
    if len(hdrs) != 1:
        return raw, None, [f"{len(hdrs)} headers (.hdr), exactly one expected"]
    n = hdrs[0]
    ht = h.visible_text(raw[n.start:n.end])
    if any(lab in ht for lab in HEADER_REMOVED):
        return raw, None, []
    if ht.count(HEADER_KEPT) != 1:
        return raw, None, [f"the header shows {HEADER_KEPT!r} {ht.count(HEADER_KEPT)} times (exactly one expected)"]
    old = ht.replace(HEADER_KEPT, HEADER_OLD, 1)
    return raw[:n.start] + " " + HEADER_TOKEN + " " + raw[n.end:], old, []


def header_back(text, old):
    if old is None:
        return text
    return h.norm(text.replace(HEADER_TOKEN, old, 1))


def run(root):
    errors = []
    ok, out = h.parity(root, h.path(root, h.DIGEST), h.path(root, h.DIGEST_PAGE), h.EDITION_VIEW)
    if not ok:
        errors.append("precondition (C1) not met: parity on the example digest page does not pass yet:\n" + h.short(out, 400))
    for page, want in EXPECTED.items():
        raw = h.read(root, page)
        got = h.fingerprint(raw)
        if got == want:
            continue
        raw, old_header, hproblems = header_mapped_back(raw)
        if page == h.PROFILES_PAGE:
            base, problems = without_bets_reading(raw)
            problems = hproblems + problems
            text, tproblems = talk_mapped_back(reworded_back(profiles_text_without_added_dates(root, base)),
                                               TALK_PROFILES_NEW, TALK_PROFILES_OLD)
            problems += tproblems
            reduced = sha(header_back(text, old_header))
            if reduced == want and not problems:
                continue
            errors.append(f"{page}: the visible text changed beyond the dates added on unlinked-source lines, "
                          f"the approved page-block-forms changes, the approved header change and the approved "
                          f"Talk mark on the Cyclometric event (sha256 {got}, "
                          f"after removing those {reduced}, expected {want})"
                          + "".join(f"\n  - {p}" for p in problems))
            continue
        if page == h.DIGEST_PAGE:
            text, problems = digest_ungrouped(raw)
            text, tproblems = talk_mapped_back(text, TALK_DIGEST_NEW, TALK_DIGEST_OLD)
            problems = hproblems + problems + tproblems
            reduced = sha(header_back(text, old_header))
            if reduced == want and not problems:
                continue
            errors.append(f"{page}: the visible text changed beyond the approved grouped Unconfirmed row "
                          f", the approved header change and the approved Talk mark on the Cyclometric event "
                          f"(sha256 {got}, after mapping them back {reduced}, "
                          f"expected {want})"
                          + "".join(f"\n  - {p}" for p in problems))
            continue
        reduced = sha(header_back(h.visible_text(raw), old_header))
        if reduced == want and not hproblems:
            continue
        errors.append(f"{page}: the visible text changed beyond the approved header change (sha256 {got}, "
                      f"after mapping it back {reduced}, expected {want})"
                      + "".join(f"\n  - {p}" for p in hproblems))
    return errors


if __name__ == "__main__":
    h.main(run)
