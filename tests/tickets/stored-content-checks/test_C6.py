"""C6: a link in the content of a page built from the page kit (outside the
header, .hdr) whose href holds a "[... page address]" placeholder, in any
case, never reaches a reader as a dead link: the page's own script
(templates/page-kit/kit.js), when the page opens, turns it into plain text
that keeps its words. A link with a real address ("https://...", "#...") is
left as it is. check-pages.py without a flag behaves exactly as on main.

(The published-page check mode, check-pages --published, was dropped from
this ticket: stored pages mark every edition view hidden, and pages
published before keep the old kit, which a run may not change. No test
requires that mode, and none tests for its absence.)

No browser: kit.js is read statically, as test_C8.py reads it, with the same
reading of steps (a top-level statement; it runs at open unless its code sits
inside an addEventListener callback for an event other than DOMContentLoaded,
load, pageshow or readystatechange; a top-level function counts when a step
that runs at open calls it). The helpers are test_C8.py's own.

1. Content step: a step that runs at open
   - selects links: querySelectorAll / querySelector / getElementsByTagName /
     getElementsByClassName with a selector, or document.links;
   - reads the href as written (getAttribute('href'), or a selector testing
     the attribute, as [href*=...]; the href property is the resolved URL);
   - turns the link into plain text at open (replaceWith, replaceChild,
     createTextNode, outerHTML =, insertAdjacentText/HTML, or
     removeAttribute('href')), keeping its words (textContent, innerText,
     innerHTML, childNodes, firstChild or createTextNode, or
     removeAttribute('href'), which leaves the words in place);
   - holds a test (regular expression, RegExp, includes, indexOf,
     startsWith, endsWith, or an [href op "value" i] selector, the i flag
     read) that matches every placeholder form in any case, with or without
     an anchor ("[profiles page address]#sorrel", "[Profiles Page
     Address]#inkhaus", "[STORIES PAGE ADDRESS]", ...), and no real address
     ("https://...", "https://...#sorrel", "#", "#sorrel", "#week-..."); no
     test in the step matches both a placeholder and a real address.
2. Fixture page fixtures/pages/content-links.html (a run's weekly page,
   invented Groundline data, placeholder header links and data-address as a
   run writes them) with content links: an item title "[profiles page
   address]#sorrel", a table row "[Profiles Page Address]#inkhaus", a story
   "[STORIES PAGE ADDRESS]#evidence-vaults", a previous digest "[digest page
   address]#week-2026-12-07", and two real links ("#three-things-to-remember"
   and an https profiles address with #sorrel), plus a source link
   https://sorrel.example/releases. Evaluated statically with kit.js
   inlined: the step's selectors (a small CSS selector reader: tags,
   classes, ids, attribute selectors with the i flag, :not, :is, :where,
   descendant and child) select every placeholder link in the content, its
   test matches each of their hrefs, and no test of the step matches the
   href of a real content link.
3. check-pages.py default mode is main's: main's script at ae3de73
   (fixtures/main/check-pages.py.txt) and the pull request's give the same
   exit code and the same output on: no argument (docs/), every page in
   fixtures/pages/, content-links.html and run-shape.html with the kit
   inlined, a run-shape page with a bare level "High 4" (an R4 fault), two
   pages at once, and --view week-2026-12-14 on content-links.html.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402
import test_C8 as c8  # noqa: E402  (the static JavaScript reader; its own test runs only as __main__)

KIT_JS, KIT_CSS = "templates/page-kit/kit.js", "templates/page-kit/kit.css"
MAIN_PAGES = os.path.join(h.FIXTURES, "main", "check-pages.py.txt")
CONTENT = os.path.join(h.PAGES, "content-links.html")
RUN_SHAPE = os.path.join(h.PAGES, "run-shape.html")
PH = re.compile(r"\[[^\]]*page address\]", re.I)
PLACEHOLDERS = {"[page address]", "[digest page address]", "[profiles page address]", "[stories page address]",
                "[Page Address]", "[Profiles Page Address]", "[STORIES PAGE ADDRESS]",
                "[profiles page address]#sorrel", "[Profiles Page Address]#inkhaus",
                "[STORIES PAGE ADDRESS]#evidence-vaults", "[digest page address]#week-2026-12-07"}
REAL = {"https://claude.ai/public/artifacts/0e5a7c1d-groundline-editions",
        "https://claude.ai/public/artifacts/7b2f9e40-groundline-profiles",
        "https://claude.ai/public/artifacts/7b2f9e40-groundline-profiles#sorrel",
        "https://claude.ai/public/artifacts/c41d93aa-groundline-stories#evidence-vaults",
        "https://sorrel.example/releases", "#", "#sorrel", "#inkhaus", "#three-things-to-remember",
        "#week-2026-11-30"}
UNWRAP = [r"\.replaceWith\s*\(", r"\.replaceChild\s*\(", r"createTextNode\s*\(", r"\.outerHTML\s*=(?!=)",
          r"insertAdjacent(?:Text|HTML)\s*\(", r"removeAttribute\(\s*['\"]href['\"]"]
WORDS = r"textContent|innerText|innerHTML|childNodes|firstChild|createTextNode|removeAttribute\(\s*['\"]href['\"]"
SELECT_CALL = re.compile(r"\.(querySelectorAll|querySelector|getElementsByTagName|getElementsByClassName)\s*\(\s*$")


# ---------- a small CSS selector reader ----------

class Unsupported(Exception):
    pass


def split_top(s, sep=","):
    out, depth, quote, cur = [], 0, None, ""
    for c in s:
        if quote:
            cur += c
            if c == quote:
                quote = None
            continue
        if c in "'\"":
            quote = c
        elif c in "([":
            depth += 1
        elif c in ")]":
            depth -= 1
        elif c == sep and depth == 0:
            out.append(cur)
            cur = ""
            continue
        cur += c
    out.append(cur)
    return [x.strip() for x in out if x.strip()]


ATTR = re.compile(r"\[\s*([\w-]+)\s*(?:([*^$~|]?=)\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s\]]+))\s*([is])?\s*)?\]")


def compound_parts(comp):
    """A compound selector as a list of tests on one node."""
    tests, i = [], 0
    m = re.match(r"\*|[a-zA-Z][\w-]*", comp)
    if m:
        tag = m.group(0).lower()
        if tag != "*":
            tests.append(lambda n, t=tag: n.tag == t)
        i = m.end()
    while i < len(comp):
        rest = comp[i:]
        m = re.match(r"\.([\w-]+)", rest)
        if m:
            tests.append(lambda n, c=m.group(1): c in n.classes())
            i += m.end()
            continue
        m = re.match(r"#([\w-]+)", rest)
        if m:
            tests.append(lambda n, v=m.group(1): n.attrs.get("id") == v)
            i += m.end()
            continue
        m = ATTR.match(rest)
        if m:
            name, op = m.group(1).lower(), m.group(2)
            val = next((g for g in (m.group(3), m.group(4), m.group(5)) if g is not None), "")
            ci = m.group(6) == "i"

            def t(n, name=name, op=op, val=val, ci=ci):
                if name not in n.attrs:
                    return False
                if op is None:
                    return True
                x, v = (n.attrs.get(name) or ""), val
                if ci:
                    x, v = x.lower(), v.lower()
                return {"=": x == v, "*=": v in x, "^=": x.startswith(v), "$=": x.endswith(v),
                        "~=": v in x.split(), "|=": x == v or x.startswith(v + "-")}[op]
            tests.append(t)
            i += m.end()
            continue
        m = re.match(r":(not|is|where|matches)\(", rest)
        if m:
            depth, j = 1, m.end()
            while j < len(rest) and depth:
                depth += {"(": 1, ")": -1}.get(rest[j], 0)
                j += 1
            inner = parse_list(rest[m.end():j - 1])
            if m.group(1) == "not":
                tests.append(lambda n, inner=inner: not any(match(n, s) for s in inner))
            else:
                tests.append(lambda n, inner=inner: any(match(n, s) for s in inner))
            i += j
            continue
        raise Unsupported(comp)
    return tests


def parse_complex(sel):
    """[(combinator before, tests)], left to right; combinator ' ' or '>'."""
    toks = re.findall(r"\s*([>+~])\s*|(\s+)|((?:[^\s>+~(\[]|\[[^\]]*\]|\((?:[^()]|\([^()]*\))*\))+)", sel.strip())
    out, comb = [], None
    for c, ws, comp in toks:
        if c:
            if c in "+~":
                raise Unsupported(sel)
            comb = ">"
        elif ws:
            comb = comb or " "
        elif comp:
            out.append((comb if out else None, compound_parts(comp)))
            comb = None
    if not out:
        raise Unsupported(sel)
    return out


def parse_list(sel):
    return [parse_complex(s) for s in split_top(sel)]


def match(node, cx, k=None):
    k = len(cx) - 1 if k is None else k
    comb, tests = cx[k]
    if node is None or node.tag == "#root" or not all(t(node) for t in tests):
        return False
    if k == 0:
        return True
    if comb == ">":
        return match(node.parent, cx, k - 1)
    p = node.parent
    while p is not None and p.tag != "#root":
        if match(p, cx, k - 1):
            return True
        p = p.parent
    return False


def select(tree, how, arg):
    nodes = [n for n in tree.root.walk() if n.tag != "#root"]
    if how == "links":
        return [n for n in nodes if n.tag in ("a", "area") and "href" in n.attrs]
    if how == "getElementsByTagName":
        return [n for n in nodes if arg == "*" or n.tag == arg.lower()]
    if how == "getElementsByClassName":
        want = arg.split()
        return [n for n in nodes if all(c in n.classes() for c in want)]
    try:
        sels = parse_list(arg)
    except Unsupported:
        return [n for n in nodes if n.tag == "a"]  # a selector this reader cannot read: count it as every link
    return [n for n in nodes if any(match(n, s) for s in sels)]


# ---------- the step's tests ----------

def step_matchers(code, masked, lits, s, e):
    """Placeholder tests in [s, e): (label, predicate), as test_C8 reads them, with the i flag of an
    attribute selector read too."""
    found = []
    for lab, f in c8.matchers(code, masked, lits, s, e):
        if not lab.startswith("["):
            found.append((lab, f))
    for a, b, kind, v in lits:
        if kind != "str" or not (s <= a < e):
            continue
        for m in ATTR.finditer(v):
            if m.group(1).lower() != "href" or m.group(2) is None:
                continue
            val = next((g for g in (m.group(3), m.group(4), m.group(5)) if g is not None), "")
            op, ci = m.group(2), m.group(6) == "i"

            def f(x, op=op, val=val, ci=ci):
                v = val
                if ci:
                    x, v = x.lower(), v.lower()
                return {"=": x == v, "*=": v in x, "^=": x.startswith(v), "$=": x.endswith(v),
                        "~=": v in x.split(), "|=": x == v or x.startswith(v + "-")}[op]
            found.append((m.group(0), f))
    return found


def selections(code, masked, lits, s, e, closed):
    """The link selections a step makes at open: [(how, arg)]."""
    out = []
    for a, b, kind, v in lits:
        if kind == "str" and s <= a < e and not any(x <= a <= y for x, y in closed):
            m = SELECT_CALL.search(masked[max(s, a - 60):a])
            if m:
                out.append((m.group(1), v))
    if c8.at_open(r"document\.links\b", code, s, e, closed):
        out.append(("links", ""))
    return out


def content_step(js, tree):
    """Return (ok, why) for the content step, judged on kit.js and the fixture page tree."""
    code, masked, lits, regions = c8.open_regions(js)
    hdr = c8.header(tree)
    in_hdr = set(id(n) for n in hdr.walk()) if hdr else set()
    content_links = [n for n in tree.root.walk() if n.tag == "a" and "href" in n.attrs and id(n) not in in_hdr]
    ph_links = [n for n in content_links if PH.search(n.attrs["href"])]
    real_links = [n for n in content_links if not PH.search(n.attrs["href"])]
    if not ph_links or not real_links:
        raise h.Fail("fixture content-links.html: it must hold placeholder and real content links; the fixture is wrong")
    why = None
    for s, e, closed in regions:
        text = code[s:e]
        strs = [v for a, b, k, v in lits if k == "str" and s <= a < e]
        by_attr = re.search(r"getAttribute\(\s*['\"]href['\"]\s*\)", text)
        by_sel = any(re.search(r"\[\s*href\s*[*^$~|]?=", x) for x in strs)
        if not any(c8.at_open(p, code, s, e, closed) for p in UNWRAP):
            continue
        if not (by_attr or by_sel) or (re.search(r"\.href\b", text) and not by_attr):
            why = why or ("a step turns something into text at open but reads no link href as written "
                          "(getAttribute('href') or a selector testing the attribute)")
            continue
        if not re.search(WORDS, text):
            why = why or "a step replaces links at open but keeps none of their words (textContent, childNodes, ...)"
            continue
        ms = step_matchers(code, masked, lits, s, e)
        sep = [(lab, f) for lab, f in ms if all(f(p) for p in PLACEHOLDERS) and not any(f(r) for r in REAL)]
        if not sep:
            why = why or ("a step turns links into text at open but holds no test matching every placeholder form, in "
                          "any case and with an anchor (" + ", ".join(sorted(PLACEHOLDERS)) + "), and no real address")
            continue
        over = [lab for lab, f in ms if any(f(p) for p in PLACEHOLDERS) and any(f(r) for r in REAL)]
        if over:
            return False, "its placeholder test also matches a real address, so a working link would lose its address: " \
                + ", ".join(over)
        picked = []
        for how, arg in selections(code, masked, lits, s, e, closed):
            picked += select(tree, how, arg)
        picked = set(id(n) for n in picked)
        missed = [n.attrs["href"] for n in ph_links if id(n) not in picked]
        if missed:
            why = why or ("the step's selectors do not reach these placeholder links in the content of "
                          "content-links.html: " + ", ".join(missed))
            continue
        unmatched = [n.attrs["href"] for n in ph_links if not any(f(n.attrs["href"]) for _, f in sep)]
        if unmatched:
            why = why or "the step's test does not match these content hrefs: " + ", ".join(unmatched)
            continue
        hit = [n.attrs["href"] for n in real_links if id(n) in picked and any(f(n.attrs["href"]) for _, f in ms)]
        if hit:
            return False, "the step would turn real content links into text: " + ", ".join(hit)
        return True, ""
    return False, why or ("no step that runs when the page opens turns a link into plain text (replaceWith, "
                          "createTextNode, removeAttribute('href'), ...)")


def run(root, scratch):
    errors = []
    kit_js, kit_css = h.read(root, KIT_JS), h.read(root, KIT_CSS)
    content = open(CONTENT, encoding="utf-8").read()
    with_kit = lambda page: h.replace_once(page, "<!-- kit -->", "<style>\n" + kit_css + "</style>\n<script>\n"
                                           + kit_js + "</script>")
    content_kit = with_kit(content)
    ok, why = content_step(kit_js, c8.parse(content_kit))
    if not ok:
        errors.append(f"{KIT_JS}: content links holding a \"[... page address]\" placeholder are not turned into plain "
                      f"text when the page opens: {why}")

    # check-pages default mode is main's.
    def write(name, text):
        p = os.path.join(scratch, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p
    shape = open(RUN_SHAPE, encoding="utf-8").read()
    pages = sorted(os.path.join(h.PAGES, f) for f in os.listdir(h.PAGES) if f.endswith(".html"))
    ck = write("content-links-kit.html", content_kit)
    rk = write("run-shape-kit.html", with_kit(shape))
    r4 = write("run-shape-r4.html", with_kit(h.replace_once(
        shape, "<span><i class=\"dot h\"></i>High threat 4</span></div>\n<p>Sorrel was",
        "<span><i class=\"dot h\"></i>High 4</span></div>\n<p>Sorrel was")))
    cases = [[]] + [[p] for p in pages] + [[ck], [rk], [r4], [ck, r4], ["--view", "week-2026-12-14", ck]]
    for args in cases:
        want = h.run([sys.executable, "-I", "-B", MAIN_PAGES] + args, root)
        got = h.check_pages(root, args)
        label = " ".join(os.path.basename(a) for a in args) or "(no argument, docs/)"
        if want[0] is None or got[0] is None:
            errors.append(f"check-pages.py {label}: timed out")
        elif got != want:
            errors.append(f"check-pages.py {label} does not behave as on main: main exits {want[0]} printing\n"
                          f"{h.short(want[1], 300)}\nthe pull request exits {got[0]} printing\n{h.short(got[1], 300)}")
    return errors


if __name__ == "__main__":
    h.main(run)
