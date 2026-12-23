"""Shared helpers for the header-claude-menu ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. The tests only read files in <pr_root>.

What the tests rely on (stated in criteria.md, Reading chosen):
- The kit: templates/page-kit/snippets.html, kit.js, kit.css, icons.html.
  The example pages: docs/examples/*-page.html (built from the kit, so the
  kit's styles and script live inside each page).
- The old header actions: data-act print (Download PDF), and the share menu
  O4 (span.tip.mn, items data-act mail, slack, copytext), drawn with
  #i-dl and #i-share. Copy link is data-act="link" with #i-link.
- A stale sentence (old_rule_faults) describes the old header on our pages:
  a share menu, send by email, post to Slack, copy the page text, Download
  PDF, or a download (icon, button, PDF) that is not negated just before it
  in its clause and not Claude's own menu (Export, the ••• menu).
- Claude's menu is named by "•••" (or "⋯", or "three dots").
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

DESIGN = "docs/design-system.md"
ADAPTER = "templates/read-layer-adapters.md"
USING = "docs/using-the-system.md"
RULES = "rules/operating-rules.md"
CHANGELOG = "CHANGELOG.md"
PLUGIN = ".claude-plugin/plugin.json"
SNIPPETS = "templates/page-kit/snippets.html"
KIT_JS = "templates/page-kit/kit.js"
KIT_CSS = "templates/page-kit/kit.css"
ICONS = "templates/page-kit/icons.html"
PAGES_GLOB = "docs/examples/*-page.html"
SHARE_ANCHOR = "[System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page"
SHARE_HEADING = "How do I share my page?"

DOTS = re.compile(r"•••|⋯|\bthree dots\b", re.I)


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    try:
        errors = fn(root) or []
    except Fail as e:
        errors = [str(e)]
    if errors:
        shown = errors[:60]
        more = len(errors) - len(shown)
        print("FAIL\n- " + "\n- ".join(shown) + (f"\n- ... and {more} more" if more > 0 else ""))
        sys.exit(1)
    print("PASS")
    sys.exit(0)


def read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def pages(root):
    found = sorted(glob.glob(os.path.join(root, PAGES_GLOB)))
    if len(found) < 5:
        raise Fail(f"expected the five example pages {PAGES_GLOB}, found {len(found)}")
    out = []
    for p in found:
        with open(p, encoding="utf-8") as f:
            out.append((os.path.relpath(p, root), f.read()))
    return out


def norm(s):
    return " ".join(s.split())


# ----------------------------------------------------------------- html

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = attrs
        self.parent = parent
        self.children = []

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def has(self, cls):
        return cls in self.classes()

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()

    def ancestors(self):
        p = self.parent
        while p is not None:
            yield p
            p = p.parent

    def text(self):
        out = []
        for c in self.children:
            if isinstance(c, Node):
                if c.tag in ("script", "style", "svg"):
                    continue
                out.append(" " + c.text() + " ")
            else:
                out.append(c)
        return norm("".join(out))

    def uses(self, icon):
        return any(n.tag == "use" and any((n.attrs.get(k) or "").endswith("#" + icon)
                                          for k in ("href", "xlink:href"))
                   for n in self.iter())

    def label(self):
        cls = "." + ".".join(self.classes()) if self.classes() else ""
        act = f"[data-act={self.attrs['data-act']}]" if "data-act" in self.attrs else ""
        return f"<{self.tag}{cls}{act}> '{self.text()[:40]}'"


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is None or n.parent is None:
            return
        self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse(raw):
    b = Builder()
    b.feed(raw)
    b.close()
    return b.root


def in_script_or_style(n):
    return any(a.tag in ("script", "style") for a in n.ancestors())


def elements(doc):
    return [n for n in doc.iter() if n.tag != "#root" and n.tag not in ("script", "style")
            and not in_script_or_style(n)]


def style_text(raw):
    return "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", raw, re.S | re.I))


def script_text(raw):
    return "\n".join(re.findall(r"<script[^>]*>(.*?)</script>", raw, re.S | re.I))


def strip_js_comments(js):
    js = re.sub(r"/\*.*?\*/", " ", js, flags=re.S)
    return re.sub(r"(?m)(^|[^:\\])//[^\n]*", r"\1", js)


# ------------------------------------------------- the old header, in markup

OLD_ACTS = ("print", "mail", "slack", "copytext")
OLD_ICONS = ("i-share", "i-dl")
OLD_LABELS = ("Download PDF", "Send by email", "Post to Slack", "Copy the page text")
OLD_NAMES = re.compile(r"^\s*(share|download( pdf)?|print|export|send by email|post to slack|copy the page text)\s*$", re.I)


def markup_faults(raw, where):
    """No element of the old header in this markup: no data-act print, mail,
    slack or copytext, no .tip.mn, no use of #i-share or #i-dl, no element
    showing or named (aria-label, title) as an old action."""
    out = []
    doc = parse(raw)
    for n in elements(doc):
        act = n.attrs.get("data-act")
        if act is not None and act.strip().lower() in OLD_ACTS:
            out.append(f"{where}: {n.label()} carries data-act=\"{act}\" (removed: Share and Export are Claude's ••• menu)")
        if n.has("tip") and n.has("mn"):
            out.append(f"{where}: {n.label()} is the header share menu (.tip.mn, O4), which is removed")
        if n.tag == "use":
            ref = n.attrs.get("href") or n.attrs.get("xlink:href") or ""
            for icon in OLD_ICONS:
                if ref.endswith("#" + icon):
                    holder = next((a for a in n.ancestors() if a.tag not in ("use", "svg")), n)
                    out.append(f"{where}: {holder.label()} uses #{icon} (the share or download icon is removed)")
        for k in ("aria-label", "title"):
            v = n.attrs.get(k)
            if v is not None and OLD_NAMES.match(v):
                out.append(f"{where}: {n.label()} is named {k}=\"{v}\" (no share or download button on our pages)")
    text = doc.text() if doc else ""
    for lab in OLD_LABELS:
        if lab.lower() in text.lower():
            out.append(f"{where}: shows the text \"{lab}\" (the old header's download or share menu)")
    return out


def css_faults(css, where):
    out = []
    css = re.sub(r"/\*.*?\*/", " ", css, flags=re.S)
    for m in re.finditer(r"([^{}]*)\{", css):
        sel = m.group(1).strip()
        if re.search(r"\.mn(?![\w-])", sel):
            out.append(f"{where}: a rule styles the share menu .mn: '{sel[:80]}'")
    return out


def js_faults(js, where):
    """No handler for the old actions in this script."""
    out = []
    code = strip_js_comments(js)
    if re.search(r"\bwindow\s*\.\s*print\b|(?<![\w.])print\s*\(\s*\)", code):
        out.append(f"{where}: the script still prints the page (window.print)")
    if re.search(r"mailto:", code, re.I):
        out.append(f"{where}: the script still sends the page by email (mailto)")
    if re.search(r"copytext", code):
        out.append(f"{where}: the script still handles copytext (copy the page text)")
    for act in ("print", "mail", "slack"):
        if re.search(r"(['\"])" + act + r"\1", code):
            out.append(f"{where}: the script still names the '{act}' action")
    if re.search(r"\.mn\b", code):
        out.append(f"{where}: the script still names the share menu (.mn)")
    return out


def copy_link_js_faults(js, where):
    """Copy link stays and works: a click handler acts on data-act 'link'
    and writes to the clipboard, and a step run at open hides
    [data-act="link"] while data-address holds a "[... page address]"
    placeholder."""
    out = []
    code = strip_js_comments(js)
    m = re.search(r"""act\s*===?\s*(['"])link\1|(['"])link\2\s*===?\s*act""", code)
    if not m:
        out.append(f"{where}: no handler for data-act=\"link\" (Copy link must stay and work)")
    else:
        tail = code[m.end():m.end() + 400]
        if "clipboard" not in tail and "writeText" not in tail:
            out.append(f"{where}: the data-act=\"link\" handler does not copy to the clipboard")
    hides = False
    for stmt in re.split(r"\n(?=\(function|\S)", code):
        if (re.search(r"page address", stmt) and re.search(r"data-address", stmt)
                and re.search(r"""\[data-act=(['"]?)link\1\]""", stmt)
                and re.search(r"\.hidden\s*=\s*true|setAttribute\(\s*['\"]hidden", stmt)):
            hides = True
    if not hides:
        out.append(f"{where}: no step hides [data-act=\"link\"] while data-address holds a "
                   "\"[page address]\" placeholder")
    return out


# ---------------------------------------------------------------- prose

def lines(text):
    return text.splitlines()


def clauses(sentence):
    return [c for c in re.split(r"[;:]|\s[–—]\s|\(|\)", sentence) if c.strip()]


def sentences(text):
    """Sentences of a markdown text: each line, table cell and code line split
    at a full stop, a question or an exclamation mark followed by space."""
    out = []
    for ln in text.splitlines():
        parts = ln.split("|") if ln.lstrip().startswith("|") else [ln]
        for p in parts:
            for s in re.split(r"(?<=[.!?])\s+", p):
                if s.strip():
                    out.append(s.strip())
    return out


NEG = re.compile(r"\b(no|not|never|without|none|nor|neither|removed?|drops?|dropped)\b|n't\b", re.I)
CLAUDE_MENU = re.compile(r"•••|⋯|three dots|\bexport\b|claude'?s? (own )?(menu|share)", re.I)
STALE = [
    (re.compile(r"\bshare menu\b", re.I), "a share menu", True),
    (re.compile(r"\bmenu with send\b|\bsend (it |the page )?by e-?mail\b", re.I), "send by email", False),
    (re.compile(r"\bpost (it |the link )?to slack\b", re.I), "post to Slack", False),
    (re.compile(r"\bcopy the page text\b|\bcopy page text\b", re.I), "copy the page text", False),
    (re.compile(r"\bdownload(s|ed|ing)?\b", re.I), "a download on our pages", True),
    (re.compile(r"\bpdf\b", re.I), "a PDF download on our pages", True),
]


def negated_before(clause, start, words=7):
    before = clause[:start].split()[-words:]
    return bool(NEG.search(" ".join(before)))


def old_rule_faults(text, where):
    """Sentences that still describe the old header on our pages. A table
    row's first cell is its label: a label naming a download or a share
    menu is excused when another cell of the row names Claude's menu."""
    out = []
    for ln in text.splitlines():
        if ln.lstrip().startswith("|"):
            cs = ln.strip().strip("|").split("|")
            units = [(c, i == 0 and bool(DOTS.search(ln))) for i, c in enumerate(cs)]
        else:
            units = [(ln, False)]
        for unit, label_ok in units:
            for s in re.split(r"(?<=[.!?])\s+", unit):
                if not s.strip():
                    continue
                hit = None
                for c in clauses(s):
                    for pat, what, claude_ok in STALE:
                        m = pat.search(c)
                        if not m or negated_before(c, m.start()):
                            continue
                        if claude_ok and (label_ok or CLAUDE_MENU.search(c)):
                            continue
                        hit = what
                        break
                    if hit:
                        break
                if hit:
                    out.append(f"{where} still describes {hit}: {s.strip()[:160]!r}")
    return out


def section(text, heading, where):
    """The markdown section under the heading whose title is heading (any
    level), up to the next heading of the same or a higher level."""
    ls = text.splitlines()
    for i, ln in enumerate(ls):
        m = re.match(r"^(#+)\s+(.*?)\s*$", ln)
        if m and m.group(2).strip().lower() == heading.strip().lower():
            lvl = len(m.group(1))
            body = []
            for l2 in ls[i + 1:]:
                m2 = re.match(r"^(#+)\s", l2)
                if m2 and len(m2.group(1)) <= lvl:
                    break
                body.append(l2)
            return "\n".join(body)
    raise Fail(f"{where}: no heading '{heading}'")


def section_matching(text, pattern, where):
    ls = text.splitlines()
    for ln in ls:
        m = re.match(r"^(#+)\s+(.*?)\s*$", ln)
        if m and re.search(pattern, m.group(2), re.I):
            return section(text, m.group(2), where)
    raise Fail(f"{where}: no heading matching {pattern!r}")


def claude_artifact_notes(adapter):
    """The adapter's Claude Artifact notes: each paragraph that opens with a
    bold label holding "Claude Artifact", with the table and bullets after
    it, up to the next paragraph opening with a bold label or a heading."""
    out, cur = [], None
    for ln in adapter.splitlines():
        if ln.startswith("#") or ln.startswith("**"):
            if cur is not None:
                out.append("\n".join(cur))
                cur = None
            if ln.startswith("**") and re.match(r"^\*\*[^*]*Claude Artifact[^*]*\*\*", ln):
                cur = [ln]
            continue
        if cur is not None:
            cur.append(ln)
    if cur is not None:
        out.append("\n".join(cur))
    return out


def names_claude_menu(s, need=("share", "export")):
    """True when sentence s names Claude's ••• menu next to the page name and
    each word of need."""
    if not DOTS.search(s):
        return False
    if not re.search(r"\bnext to (the|its|the page's|a) (page )?name\b|\bby the page name\b|\bbeside (the|its) (page )?name\b", s, re.I):
        return False
    return all(re.search(r"\b" + w + r"\b", s, re.I) for w in need)


def code_blocks(text):
    return re.findall(r"^```[^\n]*\n(.*?)^```", text, re.S | re.M)


def version_tuple(v):
    return tuple(int(x) for x in v.split("."))
