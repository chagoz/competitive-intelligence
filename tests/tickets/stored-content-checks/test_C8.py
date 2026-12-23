"""C8: on a page built from the page kit, a header link (in .hdr) whose href
holds a "[... page address]" placeholder is not shown, and Copy link never
puts a placeholder or a non-address on the clipboard: while the page's
data-address holds a placeholder, the Copy link control is not shown. This
holds through the page's own script when it opens (templates/page-kit/kit.js).
check-pages --published is not part of this ticket (dropped by the lane
owner); this test neither runs nor forbids it.

No browser: kit.js is read statically, as the other page tickets read it.
kit.js is split into its top-level statements (strings, regular expressions
and comments read as such). A step "runs at open" when its code is not inside
an addEventListener callback for an event other than DOMContentLoaded, load,
pageshow or readystatechange, and is not a function only called from such a
callback (a top-level function or arrow counts when another step that runs
at open calls it).

1. Header step: a step that runs at open names ".hdr", reads each link's
   href as written (getAttribute('href') or a selector testing the attribute,
   as [href*="..."]; the href property is the resolved URL), hides at
   open (hidden, display none, visibility hidden or remove()), and holds a
   matcher (a regular expression, new RegExp, includes, indexOf, startsWith,
   endsWith, or an [href op "value"] selector) that matches every placeholder
   form, in any case ("[Profiles Page Address]" too), and no real address.
2. Copy link step: a step that runs at open names the link control
   (data-act="link"), reads data-address, hides at open and holds a matcher
   that matches every placeholder form and no real address.
3. No over-hiding: in those steps, no matcher that matches a placeholder
   also matches a real address (https addresses, "#", "#week-2026-11-30").
4. Hiding takes effect: when a step hides with the hidden attribute, kit.css
   and each example page's styles hold a [hidden] rule with display:none that
   beats the kit's own display rules on header elements (!important, or a
   higher or equal and later specificity than every ".hdr ..." or ".tip"
   rule that sets a display), so `.hdr .acts>span{display:grid}` does not
   show a hidden Copy link.
5. Example pages (docs/examples/*-page.html): each carries the kit.js text in
   its script, holds no other script text that unhides (hidden=false,
   removeAttribute('hidden')), has no inline style setting display or
   visibility and no on* attribute in its .hdr, has a Copy link control in
   .hdr, and carries data-address (a placeholder or an https address), so the
   Copy link step has an address to read. With every placeholder replaced by
   a real address, no .hdr link and no Copy link carries hidden in the markup
   and no step matcher matches any .hdr href or data-address.
Exit 0 pass, 1 fail.
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

KIT_JS = "templates/page-kit/kit.js"
KIT_CSS = "templates/page-kit/kit.css"
EXAMPLES = "docs/examples/*-page.html"
PH_FORM = re.compile(r"\[[^\]]*page address\]", re.I)
# Placeholders match in any case.
PLACEHOLDERS = {"[page address]", "[digest page address]", "[profiles page address]", "[stories page address]",
                "[Page Address]", "[Profiles Page Address]", "[STORIES PAGE ADDRESS]"}
REAL = {"https://claude.ai/public/artifacts/0e5a7c1d-groundline-editions",
        "https://claude.ai/public/artifacts/7b2f9e40-groundline-profiles",
        "https://claude.ai/public/artifacts/c41d93aa-groundline-stories",
        "#", "#inkhaus", "#week-2026-11-30"}
REPLACE = {"[page address]": "https://claude.ai/public/artifacts/0e5a7c1d-groundline-editions",
           "[digest page address]": "https://claude.ai/public/artifacts/0e5a7c1d-groundline-editions",
           "[profiles page address]": "https://claude.ai/public/artifacts/7b2f9e40-groundline-profiles",
           "[stories page address]": "https://claude.ai/public/artifacts/c41d93aa-groundline-stories"}
OPEN_EVENTS = {"domcontentloaded", "load", "pageshow", "readystatechange"}
HIDE_ATTR = [r"\.hidden\s*=(?!=)(?!\s*false)", r"setAttribute\(\s*['\"]hidden['\"]", r"toggleAttribute\(\s*['\"]hidden['\"]"]
HIDE_STYLE = [r"\.remove\(\s*\)", r"style\.display\s*=\s*['\"]none['\"]",
              r"setProperty\(\s*['\"]display['\"]\s*,\s*['\"]none", r"style\.visibility\s*=\s*['\"]hidden"]


# ---------- JavaScript, read statically ----------

def scan(js):
    """Blank comments; return (code, masked, literals). code: js with comments
    blanked. masked: code with string and regex bodies blanked too (same
    length). literals: (start, end, kind 'str'|'re', value)."""
    code, masked, lits = list(js), list(js), []
    i, n, last = 0, len(js), ""
    while i < n:
        c = js[i]
        if js.startswith("//", i):
            j = js.find("\n", i)
            j = n if j < 0 else j
            for k in range(i, j):
                code[k] = masked[k] = " "
            i = j
            continue
        if js.startswith("/*", i):
            j = js.find("*/", i + 2)
            j = n if j < 0 else j + 2
            for k in range(i, j):
                if js[k] != "\n":
                    code[k] = masked[k] = " "
            i = j
            continue
        if c in "'\"`":
            j, val = i + 1, []
            while j < n and js[j] != c:
                if js[j] == "\\" and j + 1 < n:
                    val.append(js[j + 1])
                    j += 2
                    continue
                val.append(js[j])
                j += 1
            for k in range(i + 1, min(j, n)):
                masked[k] = " "
            lits.append((i, j + 1, "str", "".join(val)))
            i, last = j + 1, "a"
            continue
        if c == "/" and (last == "" or last in "(,=:[!&|?{};+-*%<>~^" or re.search(r"\b(return|typeof)\s*$", js[:i])):
            j, cls = i + 1, False
            while j < n and js[j] != "\n":
                if js[j] == "\\":
                    j += 2
                    continue
                if js[j] == "[":
                    cls = True
                elif js[j] == "]":
                    cls = False
                elif js[j] == "/" and not cls:
                    break
                j += 1
            m = re.match(r"[a-z]*", js[j + 1:])
            flags = m.group(0)
            for k in range(i + 1, j):
                masked[k] = " "
            lits.append((i, j + 1 + len(flags), "re", (js[i + 1:j], flags)))
            i, last = j + 1 + len(flags), "a"
            continue
        if not c.isspace():
            last = c
        i += 1
    return "".join(code), "".join(masked), lits


def statements(masked):
    """Top-level statements as (start, end): split on ';' or a newline at depth 0."""
    out, depth, start = [], 0, 0
    for i, c in enumerate(masked):
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif depth == 0 and c in ";\n":
            if masked[start:i].strip():
                out.append((start, i))
            start = i + 1
    if masked[start:].strip():
        out.append((start, len(masked)))
    return out


def close_paren(masked, i):
    depth = 0
    for j in range(i, len(masked)):
        if masked[j] == "(":
            depth += 1
        elif masked[j] == ")":
            depth -= 1
            if depth == 0:
                return j
    return len(masked)


def closed_spans(masked, lits, s, e):
    """Spans inside [s, e) that do not run at open: addEventListener callbacks
    for events other than the open ones."""
    spans = []
    for m in re.finditer(r"addEventListener\s*\(", masked[s:e]):
        p = s + m.end() - 1
        ev = next((v for a, b, k, v in lits if k == "str" and a > p), "")
        if str(ev).lower() not in OPEN_EVENTS:
            spans.append((p, close_paren(masked, p)))
    return spans


def defined_name(masked, s, e):
    t = masked[s:e].lstrip()
    m = re.match(r"function\s+([\w$]+)", t)
    if m:
        return m.group(1)
    m = re.match(r"(?:const|let|var)\s+([\w$]+)\s*=\s*(?:function\b|\([^)]*\)\s*=>|[\w$]+\s*=>)", t)
    return m.group(1) if m else None


def open_regions(js):
    """For each top-level statement: (s, e, open_spans) where open_spans are the
    parts of it that run when the page opens."""
    code, masked, lits = scan(js)
    stmts = statements(masked)
    info = []
    for s, e in stmts:
        closed = closed_spans(masked, lits, s, e)
        info.append((s, e, closed, defined_name(masked, s, e)))

    def outside(p, closed):
        return not any(a <= p <= b for a, b in closed)

    out = []
    for s, e, closed, name in info:
        if name is None:
            runs = True
        else:
            runs = False
            for s2, e2, closed2, name2 in info:
                if name2 is None and (s2, e2) != (s, e):
                    for m in re.finditer(r"(?<![\w$.])" + re.escape(name) + r"\s*\(", masked[s2:e2]):
                        if outside(s2 + m.start(), closed2):
                            runs = True
                    for m in re.finditer(r"addEventListener\s*\(\s*['\"](\w+)['\"]\s*,\s*" + re.escape(name) + r"\b",
                                         code[s2:e2]):
                        if m.group(1).lower() in OPEN_EVENTS and outside(s2 + m.start(), closed2):
                            runs = True
        out.append((s, e, closed if runs else [(s, e)]))
    return code, masked, lits, out


def matchers(code, masked, lits, s, e):
    """Placeholder tests in [s, e): (label, predicate)."""
    found = []
    for a, b, kind, v in lits:
        if not (s <= a < e):
            continue
        if kind == "re":
            body, flags = v
            try:
                rx = re.compile(body, re.I if "i" in flags else 0)
            except re.error:
                continue
            found.append((f"/{body}/{flags}", lambda x, rx=rx: bool(rx.search(x))))
            continue
        before = masked[max(s, a - 40):a]
        if re.search(r"new\s+RegExp\s*\(\s*$", before):
            try:
                rx = re.compile(v)
            except re.error:
                continue
            found.append((f"RegExp('{v}')", lambda x, rx=rx: bool(rx.search(x))))
            continue
        m = re.search(r"\.(includes|indexOf|startsWith|endsWith)\s*\(\s*$", before)
        if m:
            op = m.group(1)
            f = {"includes": lambda x, v=v: v in x, "indexOf": lambda x, v=v: v in x,
                 "startsWith": lambda x, v=v: x.startswith(v), "endsWith": lambda x, v=v: x.endswith(v)}[op]
            found.append((f".{op}('{v}')", f))
        for am in re.finditer(r"\[\s*(href|data-address)\s*([*^$~|]?=)\s*([\"']?)(.*?)\3\s*[is]?\s*\]", v):
            op, val = am.group(2), am.group(4)
            f = {"*=": lambda x, val=val: val in x, "^=": lambda x, val=val: x.startswith(val),
                 "$=": lambda x, val=val: x.endswith(val), "=": lambda x, val=val: x == val,
                 "~=": lambda x, val=val: val in x.split(), "|=": lambda x, val=val: x == val or x.startswith(val + "-")}[op]
            found.append((am.group(0), f))
    return found


def at_open(pattern, code, s, e, closed):
    for m in re.finditer(pattern, code[s:e]):
        p = s + m.start()
        if not any(a <= p <= b for a, b in closed):
            return True
    return False


def find_step(js, kind, placeholders, real):
    """Return (ok, uses_hidden_attr, matchers, why)."""
    code, masked, lits, regions = open_regions(js)
    best_why = None
    for s, e, closed in regions:
        strs = [v for a, b, k, v in lits if k == "str" and s <= a < e]
        text = code[s:e]
        if kind == "hdr":
            if not any(".hdr" in x for x in strs):
                continue
            by_attr = re.search(r"getAttribute\(\s*['\"]href['\"]\s*\)", text)
            by_sel = any(re.search(r"\[\s*href\s*[*^$~|]?=", x) for x in strs)
            if not (by_attr or by_sel) or (re.search(r"\.href\b", text) and not by_attr):
                best_why = best_why or ("a step names .hdr but reads no link href as written (getAttribute('href') or "
                                        "a selector testing the attribute, as [href*=...]); the href property is the resolved URL")
                continue
        else:
            names_link = any(re.search(r"data-act\s*=\s*['\"]?link\b", x) for x in strs) or (
                "dataset.act" in text and "link" in strs)
            reads_addr = any("data-address" in x for x in strs) or "dataset.address" in text
            if not (names_link and reads_addr):
                continue
        hides_attr = any(at_open(p, code, s, e, closed) for p in HIDE_ATTR)
        hides_style = any(at_open(p, code, s, e, closed) for p in HIDE_STYLE)
        if not (hides_attr or hides_style):
            best_why = best_why or "a step names it but hides nothing when the page opens (only inside a click or other event)"
            continue
        ms = matchers(code, masked, lits, s, e)
        sep = [lab for lab, f in ms if all(f(p) for p in placeholders) and not any(f(r) for r in real)]
        if not sep:
            best_why = best_why or ("a step names it but holds no test matching every placeholder form ("
                                    + ", ".join(sorted(placeholders)) + ") and no real address")
            continue
        over = [lab for lab, f in ms if any(f(p) for p in placeholders) and any(f(r) for r in real)]
        if over:
            return False, hides_attr, ms, "its placeholder test also matches a real address (over-hiding): " + ", ".join(over)
        return True, hides_attr and not hides_style, ms, ""
    return False, False, [], best_why or "no step that runs at open names it"


# ---------- CSS ----------

def rules(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = []
    for m in re.finditer(r"([^{}@]+)\{([^{}]*)\}", css):
        for sel in m.group(1).split(","):
            out.append((sel.strip(), m.group(2), m.start()))
    return out


def spec(sel):
    s = re.sub(r"::[\w-]+", "", sel)
    ids = len(re.findall(r"#[\w-]+", s))
    cls = len(re.findall(r"\.[\w-]+|\[[^\]]*\]|:(?!not\b)[\w-]+", s))
    s2 = re.sub(r"\[[^\]]*\]|[.#:][\w-]+|\(|\)", " ", s)
    els = len([t for t in re.split(r"[\s>+~]+", s2) if t and t != "*"])
    return (ids, cls, els)


HIDDEN_LAST = re.compile(r"^(?:\*|a|span)?(?:\.(?:tip|brand))*\[hidden\](?:\.(?:tip|brand))*$")


def hidden_wins(css):
    rs = rules(css)
    hide = []
    for sel, body, pos in rs:
        last = re.split(r"\s*[>+~\s]\s*", sel.strip())[-1]
        if HIDDEN_LAST.match(last) and re.search(r"display\s*:\s*none", body):
            anc = sel[: len(sel) - len(last)]
            if all(t in (".hdr", ".nav", ".acts", ".page", ".cq") for t in re.findall(r"[.#][\w-]+|\b[a-z]+\b", anc)):
                if re.search(r"display\s*:\s*none\s*!important", body):
                    return True
                hide.append((spec(sel), pos))
    rivals = [(spec(sel), pos) for sel, body, pos in rs
              if (sel.startswith(".hdr") or sel == ".tip") and re.search(r"display\s*:\s*(?!none)", body)]
    if not hide:
        return False
    return all(any(hs > rs_ or (hs == rs_ and hp > rp) for hs, hp in hide) for rs_, rp in rivals)


# ---------- HTML ----------

class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def walk(self):
        yield self
        for k in self.kids:
            yield from k.walk()

    def hidden(self):
        n = self
        while n is not None:
            if "hidden" in n.attrs:
                return True
            n = n.parent
        return False


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "use",
        "path", "circle", "rect", "line", "polyline", "polygon", "ellipse"}


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root
        self.scripts, self.styles, self._in = [], [], None

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag in ("script", "style"):
            self._in = tag
            (self.scripts if tag == "script" else self.styles).append("")
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._in = None
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        if self._in == "script":
            self.scripts[-1] += data
        elif self._in == "style":
            self.styles[-1] += data


def parse(text):
    t = Tree()
    t.feed(text)
    return t


def header(tree):
    return next((n for n in tree.root.walk() if "hdr" in n.classes()), None)


# ---------- the test ----------

def run(root, scratch):
    errors = []
    kit = h.read(root, KIT_JS)
    pages = sorted(glob.glob(os.path.join(root, EXAMPLES)))
    if not pages:
        raise h.Fail("no docs/examples/*-page.html found")
    parsed = {}
    placeholders, real = set(PLACEHOLDERS), set(REAL)
    for p in pages:
        text = open(p, encoding="utf-8").read()
        parsed[p] = (text, parse(text))
        placeholders |= set(PH_FORM.findall(text))
        hdr = header(parsed[p][1])
        if hdr:
            real |= {a.attrs["href"] for a in hdr.walk()
                     if a.tag == "a" and a.attrs.get("href") and not PH_FORM.search(a.attrs["href"])}

    ok1, attr1, m1, why1 = find_step(kit, "hdr", placeholders, real)
    if not ok1:
        errors.append(f"{KIT_JS}: no step that runs when the page opens hides .hdr links whose href holds a "
                      f"\"[... page address]\" placeholder: {why1}")
    ok2, attr2, m2, why2 = find_step(kit, "link", placeholders, real)
    if not ok2:
        errors.append(f"{KIT_JS}: no step that runs when the page opens hides the Copy link control "
                      f"(data-act=\"link\") while data-address holds a placeholder: {why2}")

    css = h.read(root, KIT_CSS)
    if (ok1 and attr1) or (ok2 and attr2):
        if not hidden_wins(css):
            errors.append(f"{KIT_CSS}: the step hides with the hidden attribute, but no [hidden] rule with display:none "
                          "beats the kit's display rules on header elements (.hdr .acts>span{display:grid} keeps a "
                          "hidden Copy link shown)")

    kit_flat = kit.strip()
    for p, (text, tree) in parsed.items():
        name = os.path.relpath(p, root)
        script = "\n".join(tree.scripts)
        if kit_flat not in script:
            errors.append(f"{name}: its script does not carry {KIT_JS} as it is")
        else:
            rest = script.replace(kit_flat, "")
            if re.search(r"removeAttribute\(\s*['\"]hidden|\.hidden\s*=\s*false|toggleAttribute\(\s*['\"]hidden", rest):
                errors.append(f"{name}: script outside kit.js unhides elements")
        if ((ok1 and attr1) or (ok2 and attr2)) and not hidden_wins("\n".join(tree.styles)):
            errors.append(f"{name}: its styles let a display rule show a header element marked hidden")
        hdr = header(tree)
        if hdr is None:
            errors.append(f"{name}: no .hdr header")
            continue
        for n in hdr.walk():
            if re.search(r"(display|visibility)\s*:", n.attrs.get("style") or ""):
                errors.append(f"{name}: a .hdr element has an inline style setting display or visibility")
                break
        for n in hdr.walk():
            if any(k.startswith("on") for k in n.attrs):
                errors.append(f"{name}: a .hdr element carries an inline on* handler")
                break
        if not any(n.attrs.get("data-act") == "link" for n in hdr.walk()):
            errors.append(f"{name}: no Copy link control (data-act=\"link\") in .hdr")
        addr = [n.attrs.get("data-address") for n in tree.root.walk() if "data-address" in n.attrs]
        if not addr:
            errors.append(f"{name}: no element carries data-address, so Copy link copies the viewer's location, "
                          "not the page's address")
        elif not all(a and (PH_FORM.fullmatch(a) or a.startswith("https://")) for a in addr):
            errors.append(f"{name}: data-address is neither a placeholder nor an https address: {addr}")
        # Every placeholder replaced: nothing is hidden.
        full = text
        for ph in sorted(placeholders, key=len, reverse=True):
            full = full.replace(ph, REPLACE.get(ph, "https://claude.ai/public/artifacts/9f00aa11-groundline-page"))
        ftree = parse(full)
        fhdr = header(ftree)
        hrefs = [a.attrs.get("href") or "" for a in fhdr.walk() if a.tag == "a"] if fhdr else []
        addrs = [n.attrs.get("data-address") for n in ftree.root.walk() if "data-address" in n.attrs]
        if fhdr and any((a.tag == "a" or a.attrs.get("data-act") == "link") and a.hidden() for a in fhdr.walk()):
            errors.append(f"{name}: with every placeholder replaced, a header link or Copy link is still marked hidden")
        for lab, f in (m1 if ok1 else []) + (m2 if ok2 else []):
            hit = [x for x in hrefs + addrs if f(x)]
            if hit:
                errors.append(f"{name}: with every placeholder replaced, the step's test {lab} still matches {hit[0]} "
                              "(over-hiding)")

    return errors


if __name__ == "__main__":
    h.main(run)
