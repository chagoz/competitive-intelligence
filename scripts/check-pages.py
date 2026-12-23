#!/usr/bin/env python3
"""Check that example and output pages hold the design system's rules R1 to R4, R7 (only the page kit) and R8.

Usage:
  python3 scripts/check-pages.py [<page.html | folder> ...] [--view <key>] [--kit <page kit folder>]
      --kit judges R7 against that page kit instead of this script's own (CI passes the pull request's).

With no argument it checks every .html file under docs/ (from the current
folder). A folder argument checks every .html file under that folder's docs/,
or under the folder itself when it has no docs/. With --view, only the view
with that key (data-view) is checked: a run checks the edition or profile it
just published, and an older edition keeps the form it was published with.

The rules are written in docs/design-system.md, section 3:
  R1  a table's title is an eyebrow, never a bold label (.lab);
  R2  a column title, label or section title listing stories carries the
      story icon (#i-story);
  R3  a competitor or story name standing alone in a table row is .cn;
  R4  a meta line runs Talk or Implement, then the threat, then the rest; a
      level is always written "<Level> threat <n>", never bare or mixed.
R5 (a group of signals takes Talk or Implement only when they agree) is a
method rule: the run stores it, and the page draws what is stored.
  R7  a page holds only the page kit's styles and classes: one <style>, the
      kit's, and no class the kit (templates/page-kit/) does not define. A page
      that adds its own is redrawn with the components.
  R8  the Stories page shows no store words: its visible text (and its
      titles, labels and popups) holds none of the phrases
      rules/language-guidelines.md lists under Never on a page, in any case.

Prints one line per fault, starting with FAIL and naming the rule, then a
summary line. Exit 0 when every page holds the rules, 1 otherwise, 2 when a
page cannot be read. Standard library only.
"""
import os
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}
LEVEL = r"(?:High|Moderate|Low|Medium)"
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "templates", "page-kit")
# Hook classes the kit names on its pages without a style of their own (the example pages use them),
# and the header share menu's classes (mn, mr) that pages published before 2.27.0 still carry until a run
# republishes them; the kit no longer writes them.
KIT_HOOKS = {"main", "tw", "bet", "r-lede", "mn", "mr"}


def kit_classes():
    """Every class the page kit defines or writes: kit.css and sheet.css selectors, snippets.html, kit.js."""
    def read(name):
        try:
            return open(os.path.join(KIT, name), encoding="utf-8").read()
        except OSError:
            return ""
    css = re.sub(r"/\*.*?\*/", "", read("kit.css") + read("sheet.css"), flags=re.S)
    css = re.sub(r"url\([^)]*\)", "", css)
    out = set(re.findall(r"\.(-?[A-Za-z_][\w-]*)", css))
    for v in re.findall(r'class="([^"]*)"', read("snippets.html") + read("icons.html")):
        out.update(v.split())
    js = read("kit.js")
    for v in re.findall(r"class=\\?[\"']([^\"'\\]*)", js) + re.findall(r"class(?:Name\s*=|List\.(?:add|toggle|remove)\()\s*'([^']*)'", js):
        out.update(v.split())
    return out | KIT_HOOKS


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.kids = tag, attrs, parent, []

    def cls(self, c):
        return c in (self.attrs.get("class") or "").split()

    def walk(self):
        yield self
        for k in self.kids:
            if isinstance(k, Node):
                yield from k.walk()

    def els(self):
        return [k for k in self.kids if isinstance(k, Node)]

    def text(self, skip=None):
        out = []
        for k in self.kids:
            if isinstance(k, Node):
                if k.tag in ("script", "style", "svg") or (skip and skip(k)):
                    continue
                out.append(" " + k.text(skip) + " ")
            else:
                out.append(k)
        return " ".join("".join(out).split())

    def up(self):
        p = self.parent
        while p is not None:
            yield p
            p = p.parent

    def inside(self, test):
        return any(test(a) for a in self.up())

    def icon(self, name):
        return any(n.tag == "use" and (n.attrs.get("href") or n.attrs.get("xlink:href") or "").endswith("#" + name)
                   for n in self.walk())


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node("#root", {}, None)

    def handle_starttag(self, tag, attrs):
        n = Node(tag, {k: v or "" for k, v in attrs}, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, {k: v or "" for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def is_item(n):
    return n.tag == "article" or n.cls("it")


def chrome(n):
    # The page's own frame: header, navigation, side rail, back link, footer, the rail key.
    return n.cls("hdr") or n.cls("nav") or n.cls("rail") or n.cls("back") or n.tag == "footer" or n.cls("key")


def counts(n):
    # Where a level is a count, not a score: edition rows (H2), the threat summary (L7), the rail key,
    # and a list tooltip's header ("November 2026 · 2 High threat").
    return n.cls("rk") or n.cls("risk") or n.cls("key") or (n.tag == "small" and n.inside(lambda a: a.cls("pop")))


def meta_parts(m):
    parts = []
    for k in m.kids:
        if isinstance(k, Node):
            if k.tag in ("script", "style"):
                continue
            t = k.text(skip=lambda x: x.cls("pop"))
            if k.cls("ti") and not t:
                t = "Talk" if k.icon("i-talk") else "Implement"
            if t:
                parts.append((k, t))
        else:
            parts += [(None, " ".join(p.split())) for p in re.split(r"[·|]", k) if p.strip()]
    return parts


def kind(node, t):
    if (node is not None and node.cls("ti")) or t in ("Talk", "Implement"):
        return 0
    return 1 if re.match(LEVEL + r"\b", t) else 2


GUIDELINES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rules", "language-guidelines.md")


def never_on_page():
    """The phrases rules/language-guidelines.md lists under Never on a page, as [(phrase, instead)]."""
    try:
        text = open(GUIDELINES, encoding="utf-8").read()
    except OSError:
        return []
    part = re.split(r"(?m)^### Never on a page\b.*$", text, maxsplit=1)
    out = []
    if len(part) == 2:
        for line in re.split(r"(?m)^#{2,3} ", part[1], maxsplit=1)[0].splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            m = re.fullmatch(r"`([^`]+)`", cells[0]) if line.strip().startswith("|") and len(cells) >= 3 else None
            if m:
                out.append((m.group(1), cells[2]))
    return out


def faults(raw, view=None):
    tree = Tree()
    tree.feed(raw)
    tree.close()
    body = next((n for n in tree.root.walk() if n.tag == "body"), tree.root)
    if view is not None:
        body = next((n for n in tree.root.walk() if n.attrs.get("data-view") == view), None)
        if body is None:
            return [f"no view '{view}' on the page"]
    out = []
    # R1: the element just before a table (a subtitle skipped; through the wrappers the table opens) is never a label.
    for t in (n for n in body.walk() if n.tag == "table"):
        cur, prev = t, None
        while cur.parent is not None:
            sib = cur.parent.els()
            j = sib.index(cur) - 1
            while j >= 0 and (sib[j].cls("sub") or sib[j].tag in ("script", "style")):
                j -= 1
            if j >= 0:
                prev = sib[j]
                break
            if cur.parent.cls("sec") or is_item(cur.parent) or cur.parent.tag in ("section", "details", "body"):
                break
            cur = cur.parent
        # A line whose words are all bold (a colon after them allowed), whatever element holds it, is a bold label.
        bt = " ".join(x.text() for x in prev.walk() if x.tag in ("b", "strong") and not x.inside(lambda a: a is not prev and a.tag in ("b", "strong"))) if prev is not None else ""
        bold = prev is not None and prev.tag in ("p", "div", "span") and bool(bt) and " ".join(prev.text().rstrip(" :").split()) == " ".join(bt.split())
        # A short line with no full stop standing over a table is its title, and a title is an eyebrow.
        short = prev is not None and prev.tag in ("p", "div", "span") and not prev.cls("eyebrow") and not prev.attrs.get("class") \
            and 0 < len(prev.text().split()) <= 6 and not prev.text().rstrip().endswith((".", "?", "!"))
        if prev is not None and (prev.cls("lab") or bold or short or prev.tag in ("h4", "h5", "h6")):
            out.append(f"R1 the table under '{prev.text()[:60]}' is titled with a bold label (.lab); a table's title is an eyebrow (p.eyebrow.tt)")
    # R8: no store words in what a reader sees: the text, and the titles, labels and popups an element carries.
    # Judged on the Stories page only (a story list, table.sty, with no profiles hub and no editions): the run draws
    # it wholly from stored fields, so any store word there is one the run wrote on the page. A profile or an edition
    # shows stored prose, and an older one keeps the words it was written with (check-data judges new content).
    # The header's current link (a.on) reading Stories marks it too, so an empty Stories page is judged as well.
    stories_page = (any(n.tag == "table" and n.cls("sty") for n in tree.root.walk()) and not any(
        (n.tag == "table" and n.cls("hub")) or n.attrs.get("id") == "editions" for n in tree.root.walk())) or any(
        n.tag == "a" and n.cls("on") and n.text() == "Stories" for n in tree.root.walk())
    seen = [] if not stories_page else [body.text()] + [n.attrs.get(a, "") for n in body.walk() for a in ("title", "aria-label", "alt", "data-full")]
    shown = " ".join(" ".join(seen).split())
    # Longer phrases first, so "Signal history row" is named once, not again as "Signal history".
    for phrase, instead in sorted(never_on_page() if stories_page else [], key=lambda p: -len(p[0])):
        hit = re.search(r"(?i)(?<!\w)" + r"\s+".join(re.escape(w) for w in phrase.split()) + r"(?!\w)", shown)
        if hit:
            shown = shown[:hit.start()] + " " + shown[hit.end():]
            out.append(f'R8 the page shows the store words "{hit.group(0)}" (Never on a page): {instead}')
    # R2: a column title, label or section title that lists stories carries the story icon.
    for n in body.walk():
        if not (n.tag in ("th", "summary") or n.cls("eyebrow") or n.cls("lab")):
            continue
        if chrome(n) or n.inside(lambda a: chrome(a) or a.cls("pop")):
            continue
        tx = n.text()
        if re.match(r"(?i)(?:the |our |all |every )?stor(y|ies)\b", re.sub(r"^\W+", "", tx)) and not n.icon("i-story"):
            out.append(f"R2 '{n.text()[:60]}' lists stories without the story icon (#i-story)")
    # R3: a competitor or story name standing alone in a row is .cn.
    for t in (n for n in body.walk() if n.tag == "table"):
        ths = [x for x in t.walk() if x.tag == "th"]
        first_th = re.sub(r"^\W+", "", ths[0].text()) if ths else ""
        if not (any(t.cls(c) for c in ("cmp", "sty", "cis2", "hub")) or re.match(r"(?i)(competitor|story|company)\b", first_th)):
            continue
        for tr in (x for x in t.walk() if x.tag == "tr"):
            cells = tr.els()
            tds = [c for c in cells if c.tag == "td"]
            if not tds or any(c.tag == "th" for c in cells):
                continue
            if not any(x.cls("cn") for x in tds[0].walk()):
                out.append(f"R3 the name '{tds[0].text()[:40]}' standing alone in a row is not semibold (.cn)")
    for w in (n for n in body.walk() if n.cls("wr")):
        e = w.els()
        if e and not any(x.cls("cn") for x in e[0].walk()):
            out.append(f"R3 the watch list name '{e[0].text()[:40]}' is not semibold (.cn)")
    # R4: meta order.
    for m in (n for n in body.walk() if n.cls("meta")):
        if m.inside(lambda a: a.cls("pop")):
            continue
        ks = [(kind(nd, t), t) for nd, t in meta_parts(m)]
        for (a, ta), (b, tb) in zip(ks, ks[1:]):
            if b < a:
                out.append(f"R4 the meta line '{' | '.join(t for _, t in ks)[:80]}' puts '{tb}' after '{ta}': Talk or Implement first, then the threat, then the rest")
                break
    # R4: every level reads "<Level> threat <n>".
    chunks = []

    def flat(n):
        for k in n.kids:
            if isinstance(k, Node):
                if k.tag in ("script", "style", "svg", "head", "title") or counts(k):
                    chunks.append(" | ")
                else:
                    flat(k)
            else:
                chunks.append(" " + k + " ")
    flat(body)
    text = " ".join("".join(chunks).split())
    ctx = lambda m: text[max(0, m.start() - 30):m.end() + 8]
    for m in re.finditer(r"\b" + LEVEL + r"\s+threat\b(?!\s*[1-5]\b)", text):
        out.append(f"R4 a level without its number: '{ctx(m)}'; write '<Level> threat <n>'")
    # A level followed by a number in any other way: "High 4/5", "High · 4", "High: 4/5", "High - 4", "High (4/5)".
    for m in re.finditer(r"\b" + LEVEL + r"\b(?!\s+threat\s+[1-5]\b)[^\w]{0,4}[1-5](?:/5)?\b", text):
        out.append(f"R4 a level not written '<Level> threat <n>': '{ctx(m)}'")
    for m in re.finditer(r"(?i)\bthreat\s*:\s*" + LEVEL + r"\b", text):
        out.append(f"R4 a level not written '<Level> threat <n>': '{ctx(m)}'")
    # The level is the band of its number: Low 1 or 2, Moderate 3, High 4 or 5.
    for m in re.finditer(r"\b(High|Moderate|Low) threat ([1-5])\b", text):
        if {"1": "Low", "2": "Low", "3": "Moderate", "4": "High", "5": "High"}[m.group(2)] != m.group(1):
            out.append(f"R4 '{m.group(0)}' is not the level of {m.group(2)}: '{ctx(m)}'")
    for m in re.finditer(r"\bMedium\s+threat\b", text):
        out.append(f"R4 'Medium' is never a level: '{ctx(m)}'; write Moderate")
    for n in body.walk():
        if n.tag in ("td", "th", "span", "b", "strong", "em", "i", "a", "small", "label", "p", "li", "dd", "dt", "div", "u") and not counts(n) and not n.inside(counts):
            if re.fullmatch(LEVEL, n.text()):
                out.append(f"R4 a bare level '{n.text()}' with no 'threat <n>'")
    # R4: a threat dot is the colour of the level written beside it.
    nopop = lambda x: x.cls("pop")
    for d in (n for n in body.walk() if n.cls("dot")):
        if d.parent is None or counts(d.parent) or d.parent.inside(counts):
            continue
        if "style" in d.attrs:
            out.append("R4 a threat dot coloured by an inline style; its colour comes from its class (h, m or l)")
            continue
        cols = [c for c in ("h", "m", "l") if d.cls(c)]
        if len(cols) > 1:
            out.append(f"R4 a threat dot carries {len(cols)} colours")
            continue
        # The level the dot stands beside: climb out of wrappers that hold no words, then read the words after it,
        # else the words of the element it sits in (tooltips left out).
        cur = d
        while cur.parent is not None and not cur.parent.text(skip=nopop) and cur.parent is not body:
            cur = cur.parent
        par = cur.parent
        if par is None:
            continue
        sib = par.kids[par.kids.index(cur) + 1:]
        after = " ".join(k.text(skip=nopop) if isinstance(k, Node) else k for k in sib if not (isinstance(k, Node) and nopop(k)))
        m = re.match(r"\s*(High|Moderate|Low) threat [1-5]\b", " ".join(after.split())) or re.search(r"(High|Moderate|Low) threat [1-5]\b", par.text(skip=nopop))
        want = {"High": "h", "Moderate": "m", "Low": "l"}.get(m.group(1)) if m else None
        if want and cols != [want]:
            out.append(f"R4 the dot beside '{m.group(0).strip()}' is not the {m.group(1)} colour")
    # R4: a Talk or Implement mark shows its own icon: the bubble beside Talk, the rocket beside Implement.
    for n in (x for x in body.walk() if x.cls("ti")):
        t = n.text()
        ic = "talk" if n.icon("i-talk") else "impl" if any(n.icon(k) for k in ("i-rocket", "i-impl-a", "i-impl-b", "i-impl-c")) else None
        if (t == "Talk" and ic != "talk") or (t == "Implement" and ic != "impl") or (not t and ic is None):
            out.append(f"R4 the mark '{t or 'no word'}' does not carry its own icon")
    # Every icon sits only in its own place (outside the page's frame): a mark, a status, a gap or info line, a
    # certainty word, a sort arrow, the copy button, the search field, or a story list's title, before its words.
    GAPS = r"(?:Not scanned|Stopped early|Could not be read|Not confirmed|Unconfirmed|Missing)\b"
    IMPL = ("i-rocket", "i-impl-a", "i-impl-b", "i-impl-c")
    def placed(h, x):
        if h == "i-talk" or h in IMPL:
            return x.cls("ti")
        if h == "i-up":
            return x.cls("gw") or x.cls("ph")
        if h == "i-alert":
            return x.cls("gl") or x.cls("u") or bool(re.match(GAPS, x.text()))
        if h == "i-info":
            return x.cls("gl")
        if h == "i-ok":
            return x.cls("u")
        if h == "i-arrow":
            return x.tag == "th"
        if h == "i-copy":
            return x.tag == "button" and x.cls("cp")
        if h == "i-search":
            return x.cls("search")
        if h == "i-story":
            return (x.tag in ("th", "summary") or x.cls("eyebrow") or x.cls("lab") or x.cls("st")) and not "".join(
                k for k in x.kids[:x.kids.index(svg_)] if isinstance(k, str)).strip()
        return False
    for u in (n for n in body.walk() if n.tag == "use"):
        svg_ = u.parent if u.parent is not None and u.parent.tag == "svg" else u
        x = svg_.parent
        if x is None or chrome(x) or x.inside(chrome):
            continue
        h = (u.attrs.get("href") or u.attrs.get("xlink:href") or "").split("#")[-1]
        if not placed(h, x):
            out.append(f"R4 the icon '{h}' sits where it does not belong: '{x.text()[:40]}'")
    # A meta line draws one dot per level it writes.
    for m in (n for n in body.walk() if n.cls("meta") and not n.inside(lambda a: a.cls("pop"))):
        nd = sum(1 for x in m.walk() if x.cls("dot") and not x.inside(lambda a: a.cls("pop")))
        nl = len(re.findall(r"(?:High|Moderate|Low) threat [1-5]\b", m.text(skip=lambda x: x.cls("pop"))))
        if nd > nl:
            out.append(f"R4 the meta line '{m.text()[:60]}' draws {nd} threat dots for {nl} level(s)")
    # A Talk or Implement word in a meta line is a mark (.ti), with its icon.
    for m in (n for n in body.walk() if n.cls("meta")):
        for k in m.els():
            if k.text() in ("Talk", "Implement") and not k.cls("ti"):
                out.append(f"R4 the word '{k.text()}' in a meta line is not drawn as a mark (.ti) with its icon")
    # A story's status: Growing always carries the up arrow, and the up arrow means Growing.
    for n in body.walk():
        if n.cls("gw") or (n.cls("ph") and n.icon("i-up")):
            if n.text() != "Growing" or not n.icon("i-up") or any(n.icon(k) for k in ("i-down", "i-flat")):
                out.append(f"R4 the status '{n.text()[:30]}' does not match its arrow: Growing always carries the up arrow, and only Growing")
    for td in (x for x in body.walk() if x.tag == "td" and x.text() == "Growing"):
        if not any(k.cls("gw") for k in td.walk()):
            out.append("R4 the status 'Growing' without its up arrow (.gw)")
    out += kit_only(tree.root, body, view)
    return out


# Inline style properties the kit's own pages use. Anything else is a style of the page's own.
KIT_INLINE = {"display", "margin-top", "text-decoration"}


def css_rules(txt):
    """The innermost rules of a style text (selector and body), comments and spaces removed."""
    txt = re.sub(r"\s+", "", re.sub(r"/\*.*?\*/", "", txt, flags=re.S))
    return set(re.findall(r"[^{}]+\{[^{}]*\}", txt))


def kit_css():
    """Every rule the kit's styles hold: fonts.css, kit.css and sheet.css."""
    try:
        return css_rules("".join(open(os.path.join(KIT, n), encoding="utf-8").read()
                                 for n in ("fonts.css", "kit.css", "sheet.css")))
    except OSError:
        return None


def kit_only(root, body, view):
    """R7: only the kit's one <style>, no stylesheet links, the kit's classes, the kit's inline styles."""
    out, kit = [], kit_classes()
    styles = [n for n in root.walk() if n.tag == "style"]
    if len(styles) > 1:
        out.append(f"R7 the page holds {len(styles)} <style> blocks; only the kit's one is allowed: redraw with the page kit's components")
    links = [n for n in root.walk() if n.tag == "link" and "stylesheet" in (n.attrs.get("rel") or "").lower()]
    if links:
        out.append("R7 the page links a stylesheet; only the kit's one <style> is allowed: redraw with the page kit's components")
    ref = kit_css()
    for n in styles:
        raw = "".join(k for k in n.kids if isinstance(k, str))
        css = re.sub(r"/\*.*?\*/", "", raw, flags=re.S)
        css = re.sub(r"url\([^)]*\)", "", css)
        own = sorted(set(re.findall(r"\.(-?[A-Za-z_][\w-]*)", css)) - kit)
        if re.search(r"@import", css, flags=re.I):
            out.append("R7 the <style> imports a stylesheet; only the kit's one <style> is allowed: redraw with the page kit's components")
        if own:
            out.append(f"R7 a <style> defines classes the kit does not have: {', '.join(own[:8])}")
        elif ref is not None and css_rules(raw) - ref:
            # Every rule of the style must be one of today's kit rules, on a whole page and on one view: the run
            # embeds the current kit each time it publishes, so a page it is about to publish holds no other rule.
            out.append("R7 the <style> holds rules the page kit does not (templates/page-kit): "
                       "a rule was added or changed; restyle through the kit, never on the page")
    seen, inline = set(), set()
    for n in body.walk():
        in_svg = n.tag != "svg" and n.inside(lambda a: a.tag == "svg")
        if not in_svg:
            for c in (n.attrs.get("class") or "").split():
                if c not in kit:
                    seen.add(c)
        for decl in (n.attrs.get("style") or "").split(";"):
            prop = decl.split(":", 1)[0].strip().lower()
            if prop and prop not in KIT_INLINE:
                inline.add(prop)
    if seen:
        out.append(f"R7 classes the page kit does not have: {', '.join(sorted(seen)[:8])}; draw each part with its component")
    if inline:
        out.append(f"R7 inline styles the page kit does not use: {', '.join(sorted(inline)[:8])}; draw each part with its component")
    return out


def pages(args):
    if not args:
        args = ["."]
    out = []
    for a in args:
        if os.path.isdir(a):
            root = os.path.join(a, "docs") if os.path.isdir(os.path.join(a, "docs")) else a
            for d, _, fs in os.walk(root):
                out += [os.path.join(d, f) for f in fs if f.lower().endswith(".html")]
        else:
            out.append(a)
    return sorted(out)


def main():
    global KIT
    args, view = sys.argv[1:], None
    if "--kit" in args:
        # The page kit to judge pages against. CI passes the pull request's own kit, so a pull request that
        # changes the kit and rebuilds its pages with it is judged against the kit it ships, not main's.
        i = args.index("--kit")
        if i + 1 >= len(args) or not all(os.path.isfile(os.path.join(args[i + 1], n))
                                          for n in ("fonts.css", "kit.css", "sheet.css")):
            print("FAIL --kit needs the page kit's folder, holding fonts.css, kit.css and sheet.css")
            sys.exit(2)
        KIT = args[i + 1]
        args = args[:i] + args[i + 2:]
    if "--view" in args:
        i = args.index("--view")
        if i + 1 >= len(args):
            print("FAIL --view needs a view key")
            sys.exit(2)
        view = args[i + 1]
        args = args[:i] + args[i + 2:]
    files = pages(args)
    bad = 0
    for p in files:
        try:
            raw = open(p, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"FAIL {p}: cannot read it ({e})")
            sys.exit(2)
        for f in faults(raw, view):
            bad += 1
            print(f"FAIL {p}: {f}")
    if bad:
        print(f"{bad} fault(s) on {len(files)} page(s). Rules: docs/design-system.md, section 3.")
        sys.exit(1)
    print(f"PASS {len(files)} page(s) hold R1 to R4")
    sys.exit(0)


if __name__ == "__main__":
    main()
