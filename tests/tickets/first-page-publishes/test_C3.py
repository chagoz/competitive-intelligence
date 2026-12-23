"""C3: a competitor name with no profile on the page shows as text, never as
a broken link.

Asserts, with the page opened in a headless browser so kit.js runs:
 1. fixtures/profiles-page.html (invented names) with the pull request's
    templates/page-kit/kit.js: the hub row and the in-profile mentions of
    competitors that have no view on the page (#tessaline, #oxenridge) are
    no longer links, and their names still show as text. Every link that
    works stays a link with its address: the links to the views on the page
    (#quillbay, #marrowfield, #home), the link to a section of a view
    (#quillbay--where-we-win), the back links (#), and the source link.
 2. The pull request's docs/examples/groundline-profiles-page.html, with its
    own embedded kit.js, after the test adds a hub row and a mention in the
    Sorrel view linking to #nowhere-co, a competitor with no view on the
    page: no link to #nowhere-co is left, "Nowhere Co" still shows, and
    every link the example page holds to one of its own views, its back
    links and a link the test adds to a section of the Sorrel view stay
    links.
 3. The method says what another page does, where kit.js cannot see the
    profiles page: in rules/operating-rules.md section 11 Publishing
    profiles (Claude Artifact) or the Claude Artifact paragraphs of
    templates/read-layer-adapters.md, one sentence names a competitor (or
    its name or link), says it shows as text, and says when: it has no
    profile or view on the profiles page (a negation such as no, not,
    without or missing, followed within 60 characters by profile or view).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def counts(page, href):
    return sum(1 for l in page.links if l[0] == href)


def fixture_case(root):
    errors = []
    kit = h.read(root, h.KIT_JS)
    raw = h.read_fixture("profiles-page.html").replace("<!--KIT-->", "<script>\n" + kit + "\n</script>")
    page = h.Page(h.render(raw))
    where = "fixtures/profiles-page.html with the pull request's kit.js"
    for gone, name, n in (("tessaline", "Tessaline", 2), ("oxenridge", "Oxenridge", 1)):
        left = counts(page, "#" + gone)
        if left:
            errors.append(f"{where}: {left} link(s) to #{gone} are still links, but the page has no {gone} "
                          "view; a competitor with no profile on the page shows as text")
        if page.text.count(name) < n:
            errors.append(f"{where}: the name {name} shows {page.text.count(name)} time(s) after open, "
                          f"expected {n}: the words stay when the link goes")
    for href, n in (("#quillbay", 2), ("#marrowfield", 2), ("#home", 1), ("#quillbay--where-we-win", 1),
                    ("#", 3), ("https://quillbay.example/press", 1)):
        got = counts(page, href)
        if got != n:
            errors.append(f"{where}: {got} link(s) to {href!r} after open, expected {n}: a link that works "
                          "stays a link")
    return errors


def example_case(root):
    errors = []
    raw = h.read(root, h.PROFILES_PAGE)
    before = h.Page(raw)
    if "sorrel" not in before.views:
        raise h.Fail(f"{h.PROFILES_PAGE} has no sorrel view to add a mention to")
    m = re.search(r'(<table class="[^"]*\bhub\b[^"]*"[^>]*>.*?<tbody[^>]*>)', raw, re.S)
    if not m:
        raise h.Fail(f"{h.PROFILES_PAGE} has no hub table (table.tb.hub with a tbody)")
    row = ('<tr><td data-v="nowhere co"><a class="cn" href="#nowhere-co">Nowhere Co</a>'
           '<span class="d2">Invented, no profile here</span></td><td data-v="1">Low threat 1</td>'
           '<td data-v="3 · Watch">3 · Watch</td><td class="g" data-v="2026-11-01">1 Nov 2026</td></tr>')
    raw = raw[: m.end()] + row + raw[m.end():]
    section = next((i for i in sorted(before.ids) if i.startswith("sorrel--")), None)
    v = re.search(r'<[^>]*\bdata-view="sorrel"[^>]*>', raw)
    probe = ('<p class="fpp-probe">Seen beside <a class="cn" href="#nowhere-co">Nowhere Co</a>'
             + (f' and <a href="#{section}">this section</a>' if section else "") + ".</p>")
    raw = raw[: v.end()] + probe + raw[v.end():]
    page = h.Page(h.render(raw))
    where = h.PROFILES_PAGE + " with a hub row and a mention added for #nowhere-co"
    left = counts(page, "#nowhere-co")
    if left:
        errors.append(f"{where}: {left} link(s) to #nowhere-co are still links, but the page has no "
                      "nowhere-co view; a competitor with no profile on the page shows as text")
    if page.text.count("Nowhere Co") < 2:
        errors.append(f"{where}: 'Nowhere Co' shows {page.text.count('Nowhere Co')} time(s) after open, "
                      "expected 2: the words stay when the link goes")
    for view in sorted(before.views):
        n = counts(before, "#" + view)
        if n and counts(page, "#" + view) != n:
            errors.append(f"{where}: {counts(page, '#' + view)} link(s) to #{view} after open, expected {n}: "
                          f"the page holds the {view} view, so its links stay links")
    if section and counts(page, "#" + section) < 1:
        errors.append(f"{where}: the link to #{section}, a section of the sorrel view, is no longer a link")
    if counts(page, "#") < counts(before, "#") - 1:  # the stored H2 template string is not a link after open
        errors.append(f"{where}: back links (#) went from {counts(before, '#')} to {counts(page, '#')}")
    return errors


def method_case(root):
    units = h.rules_claude_units(root) + h.adapter_claude_units(root)
    s = h.find_sentence(units, r"\bcompetitor|\bname\b", r"\btext\b",
                        r"\b(no|not|without|missing|lacks?|never had)\b.{0,60}\b(profile|view)")
    if not s:
        return [f"neither {h.RULES} Publishing profiles (Claude Artifact) nor the Claude Artifact paragraphs of "
                f"{h.ADAPTERS} say, in one sentence, that a competitor with no profile on the profiles page "
                "shows as text"]
    return []


def test(root):
    return fixture_case(root) + example_case(root) + method_case(root)


if __name__ == "__main__":
    h.main(test)
