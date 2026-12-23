#!/usr/bin/env python3
"""Give an old digest or Stories page the current page design, its content kept.

Usage: python3 scripts/refresh-page.py <saved page.html> <out.html>

A run calls it when scripts/page-version.py says a digest page (every weekly,
flash and monthly edition) or the Stories page was built with an older page
kit (operating-rules.md section 11). It keeps each view of the page as it is,
word for word, and swaps the current kit in around it:
  - the styles, the icons and the script, from templates/page-kit/;
  - the header, from the working page of that kind in docs/examples/, each
    link keeping the address it held on the old page;
  - on the digest page, the home view, which the page's script fills;
  - every upgrade step in templates/page-kit/upgrades.py above the old
    page's kit number, applied to each view in version order.
The page keeps its data-address, so it is published to the same address.

Before writing, it compares each view's words with the old page's. Any
difference, or a page it cannot read, writes nothing: the old page stays,
and the next run tries again.

Prints one line and exits:
  REFRESHED ...  0, out.html written
  CURRENT n      0, the page already has the current kit; nothing written
  KEPT reason    1, nothing written (a page from before the design system,
                 a profiles page, which scripts/render-profiles.py rebuilds,
                 or a view whose words would change)
  CANNOT READ    2, the page or the kit cannot be read (CANNOT WRITE: out.html)
"""
import html as htmlmod
import importlib.util
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
KIT = os.path.join(ROOT, 'templates', 'page-kit')
EXAMPLES = os.path.join(ROOT, 'docs', 'examples')
WORKING = {'digest': 'groundline-digest-page.html', 'stories': 'groundline-stories-page.html'}

META = re.compile(r'<meta\s+name=["\']ci-page-kit["\']\s+content=["\'](\d+)["\']', re.I)
TAGRE = re.compile(r'<(/?)([a-zA-Z][\w-]*)((?:[^>"\']|"[^"]*"|\'[^\']*\')*)>')
ATTR = re.compile(r'([^\s=/>"\']+)(?:\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>"\']+))?')
RAW = ('script', 'style', 'textarea', 'title')


class Keep(Exception):
    pass


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def attrs_of(text):
    out = {}
    for m in ATTR.finditer(text):
        v = m.group(2)
        if v is None:
            v = ''
        elif v[:1] in '"\'':
            v = v[1:-1]
        out.setdefault(m.group(1).lower(), htmlmod.unescape(v))
    return out


def tags(s):
    """Every tag of s as (start, end, closing, name, attrs), in order. Comments are skipped, and the
    insides of script, style, textarea and title are never read as tags, so a "</div>" written in a
    script or a comment cannot end a block. Quoted attribute values are read whole."""
    out, i, n = [], 0, len(s)
    while True:
        i = s.find('<', i)
        if i < 0:
            return out
        if s.startswith('<!--', i):
            j = s.find('-->', i + 4)
            i = n if j < 0 else j + 3
            continue
        m = TAGRE.match(s, i)
        if not m:
            i += 1
            continue
        name = m.group(2).lower()
        out.append((m.start(), m.end(), bool(m.group(1)), name, attrs_of(m.group(3))))
        i = m.end()
        if not m.group(1) and name in RAW:
            j = re.compile(r'</%s\s*>' % name, re.I).search(s, i)
            i = n if not j else j.start()


class Page:
    """The blocks of a saved page that the refresh needs, found by matching every <div> with its </div>."""

    def __init__(self, s):
        self.s = s
        self.tags = tags(s)
        self.divs, stack = [], []
        for t in self.tags:
            if t[3] != 'div':
                continue
            if not t[2]:
                stack.append(t)
            elif stack:
                o = stack.pop()
                self.divs.append((o[0], o[1], t[1], o[4]))
        if stack:
            raise Keep('a block on the page is not closed')
        self.divs.sort()

    def first(self, test, lo=0, hi=None):
        hi = len(self.s) if hi is None else hi
        for d in self.divs:
            if lo <= d[0] and d[2] <= hi and test(d[3]):
                return d
        return None

    def views(self, lo, hi):
        """The outermost views between lo and hi, as (key, start, end, attrs)."""
        out, edge = [], -1
        for d in self.divs:
            if lo <= d[0] and d[2] <= hi and 'data-view' in d[3] and d[0] >= edge:
                out.append((d[3]['data-view'], d[0], d[2], d[3]))
                edge = d[2]
        return out

    def has_table(self, cls, lo, hi):
        return any(t[3] == 'table' and not t[2] and lo <= t[0] < hi and cls in t[4].get('class', '').split()
                   for t in self.tags)


def cls(name):
    return lambda a: name in a.get('class', '').split()


BLOCK = {'address', 'article', 'aside', 'blockquote', 'br', 'dd', 'div', 'dl', 'dt', 'figcaption', 'figure',
         'footer', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'header', 'hr', 'li', 'main', 'nav', 'ol', 'p', 'section',
         'table', 'tbody', 'td', 'tfoot', 'th', 'thead', 'tr', 'ul'}


class Words(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        elif tag in BLOCK:
            self.parts.append(' ')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCK:
            self.parts.append(' ')

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def words(fragment):
    p = Words()
    p.feed(fragment)
    p.close()
    return ' '.join(''.join(p.parts).split())


def marks(view):
    """What a reader or a link relies on in a view besides its words: the view's own attributes, every id,
    and every link and image address (icon references aside)."""
    ts = tags(view)
    own = ts[0][4] if ts else {}
    ids = sorted(t[4]['id'] for t in ts if not t[2] and 'id' in t[4])
    refs = [t[4].get('href') or t[4].get('src') or t[4].get('data-to') for t in ts
            if not t[2] and (t[4].get('href') or t[4].get('src') or t[4].get('data-to'))]
    refs = [r for r in refs if not r.startswith('#i-')]
    labels = sorted(t[4][k] for t in ts if not t[2] for k in ('alt', 'title', 'aria-label') if k in t[4])
    return own, ids, refs, labels


def same(a, b, key):
    if words(a) != words(b):
        raise Keep('view %s would not read word for word as before' % key)
    ma, mb = marks(a), marks(b)
    for what, x, y in zip(('attributes', 'ids', 'links', 'labels'), ma, mb):
        if x != y:
            raise Keep('view %s would change its %s' % (key, what))


def header_links(page, hdr):
    """{link name: (tag start, tag end, address)} for the header's links: the brand link, then each link by its words."""
    out = {}
    ts = [t for t in page.tags if hdr[0] <= t[0] < hdr[2]]
    for k, t in enumerate(ts):
        if t[3] != 'a' or t[2]:
            continue
        end = next((u[0] for u in ts[k + 1:] if u[3] == 'a' and u[2]), hdr[2])
        name = 'brand' if 'brand' in t[4].get('class', '').split() else words(page.s[t[1]:end]).lower()
        out.setdefault(name, (t[0], t[1], t[4].get('href', '')))
    return out


def carried(addr):
    return addr.startswith('[') and addr.endswith(']') or (addr and not addr.startswith('#'))


def kind_of(page, pg):
    if page.first(lambda a: a.get('id') == 'editions', pg[0], pg[2]):
        return 'digest'
    if page.has_table('hub', pg[0], pg[2]):
        return 'profiles'
    if page.has_table('sty', pg[0], pg[2]):
        return 'stories'
    return None


def reader_words(page, pg, hdr, home):
    """The whole page block, header and digest home aside: every edition or story, and anything else, as
    its words and its marks (ids, links, labels)."""
    s = page.s
    cut = sorted(x for x in ((hdr[0], hdr[2]) if hdr else None, (home[1], home[2]) if home else None) if x)
    parts, i = [], s.index('>', pg[0]) + 1
    for a, b in cut:
        parts.append(s[i:a])
        i = b
    parts.append(s[i:pg[2]])
    whole = ' '.join(parts)
    return words(whole), marks('<div>' + whole + '</div>')[1:]


def structure(page):
    pg = page.first(cls('page'))
    if not pg or not page.views(pg[0], pg[2]):
        raise Keep('the page was built before the design system')
    kind = kind_of(page, pg)
    if kind == 'profiles':
        raise Keep('a profiles page is rebuilt from the store by scripts/render-profiles.py')
    if kind is None:
        raise Keep('the page was built before the design system')
    hdr = page.first(cls('hdr'), pg[0], pg[2])
    if not hdr:
        raise Keep('the page has no header to replace')
    views = page.views(pg[0], pg[2])
    home = next((v for v in views if kind == 'digest' and v[0] == 'home'), None)
    kept = [v for v in views if v is not home]
    if kind == 'digest':
        ed = page.first(lambda a: a.get('id') == 'editions', pg[0], pg[2])
        outside = [v[0] for v in kept if not (ed[0] <= v[1] and v[2] <= ed[2])]
        if outside:
            raise Keep('view %s sits outside the editions block' % ', '.join(outside))
        return kind, pg, hdr, home, kept, ed
    return kind, pg, hdr, home, kept, None


def refresh(text, steps, current, kit_number):
    old = Page(text)
    kind, pg, hdr, home, views, _ = structure(old)
    if not views:
        raise Keep('the page holds no view')
    address = pg[3].get('data-address', '[page address]')

    with open(os.path.join(EXAMPLES, WORKING[kind]), encoding='utf-8') as f:
        work = Page(f.read())
    wkind, wpg, whdr, whome, _, wed = structure(work)
    w = work.s

    # The header of the current kit, each link keeping the address its link of the same name held.
    was = header_links(old, hdr)
    now = header_links(work, whdr)
    lost = [n for n, (_, _, a) in was.items() if carried(a) and not a.startswith('[') and n not in now]
    if lost:
        raise Keep('the header link %s would lose its address' % ', '.join(lost))
    new_hdr, i = [], whdr[0]
    for name, (a, b, _) in sorted(now.items(), key=lambda x: x[1][0]):
        addr = was.get(name, (0, 0, ''))[2]
        tag = w[a:b]
        if carried(addr):
            tag = re.sub(r'\bhref="[^"]*"', lambda m: 'href="%s"' % htmlmod.escape(addr, quote=True), tag, count=1)
        new_hdr += [w[i:a], tag]
        i = b
    new_hdr.append(w[i:whdr[2]])
    new_hdr = ''.join(new_hdr)

    # Every view, upgraded in version order, then checked against the old one.
    kept = []
    for key, a, b, _ in views:
        view = text[a:b]
        up = view
        for n in sorted(steps):
            if kit_number < n <= current and steps[n][1] is not None:
                up = steps[n][1](up)
        same(view, up, key)
        kept.append(up)

    opening = w[wpg[0]:w.index('>', wpg[0]) + 1]
    opening = re.sub(r'\bdata-address="[^"]*"', lambda m: 'data-address="%s"' % htmlmod.escape(address, quote=True),
                     opening, count=1)
    if kind == 'digest':
        ed_open = w.index('>', wed[0]) + 1
        body = (opening + w[w.index('>', wpg[0]) + 1:whdr[0]] + new_hdr + w[whdr[2]:ed_open] + ''.join(kept)
                + '</div>' + w[wed[2]:wpg[2]])
    else:
        body = opening + w[w.index('>', wpg[0]) + 1:whdr[0]] + new_hdr + ''.join(kept) + '</div>'

    # Check the result as a reader meets it: the same views in the same order, each the same, and the
    # whole page block reading word for word as before, so nothing outside a view was dropped either.
    new = Page(body)
    nkind, npg, nhdr, nhome, nviews, _ = structure(new)
    if [v[0] for v in nviews] != [v[0] for v in views]:
        raise Keep("the views on the refreshed page are not the old page's views")
    for (key, a, b, _), (_, c, d, _) in zip(views, nviews):
        same(text[a:b], body[c:d], key)
    if reader_words(old, pg, hdr, home) != reader_words(new, npg, nhdr, nhome):
        raise Keep('something outside the views would be dropped')
    after = text[pg[2]:]
    after = re.sub(r'(?is)<script\b.*?</script\s*>|<!--.*?-->|</?(body|html)\b[^>]*>', '', after)
    if after.strip():
        raise Keep('the page holds content after its page block')
    if npg[3].get('data-address') != address:
        raise Keep('the page would lose its address')
    return kind, body, len(nviews)


def head_of(text):
    """The part of the saved page before its page block, where its kit number and title are."""
    m = re.search(r'<div\b[^>]*\bclass=["\'](?:[^"\']*\s)?page(?:\s[^"\']*)?["\']', text, re.I)
    return text[:m.start()] if m else text[:4000]


def main(argv):
    if len(argv) != 2:
        print('Usage: python3 scripts/refresh-page.py <saved page.html> <out.html>')
        return 2
    src, out = argv
    try:
        with open(src, encoding='utf-8', errors='replace') as f:
            page = f.read()
        pagekit = load(os.path.join(ROOT, 'scripts', 'page-kit.py'), 'page_kit')
        current = pagekit.kit_version()
        steps = load(os.path.join(KIT, 'upgrades.py'), 'kit_upgrades').UPGRADES
    except (OSError, ValueError, SyntaxError, AttributeError) as e:
        print('CANNOT READ %s' % e)
        return 2
    head = head_of(page)
    mk = META.search(head)
    number = int(mk.group(1)) if mk else 1
    if mk and number >= current:
        print('CURRENT %d' % number)
        return 0
    missing = [n for n in range(3, current + 1) if n not in steps]
    if missing:
        print('KEPT templates/page-kit/upgrades.py has no step for kit %s' % ', '.join(map(str, missing)))
        return 1
    try:
        kind, body, count = refresh(page, steps, current, number)
    except Keep as e:
        print('KEPT %s' % e)
        return 1
    except Exception as e:  # any surprise keeps the old page
        print('KEPT the page could not be refreshed: %s' % e)
        return 1
    titles = re.findall(r'<title>(.*?)</title>', head, re.I | re.S)
    title = htmlmod.unescape(titles[-1].strip()) if titles else 'Competitive intelligence'
    text = pagekit.assemble(body, title)
    try:
        with open(out, 'w', encoding='utf-8') as f:
            f.write(text)
    except OSError as e:
        print('CANNOT WRITE %s' % e)
        return 2
    print('REFRESHED %s page from kit %s to kit %d: %d views kept word for word, same address'
          % (kind, number if mk else 'unknown', current, count))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
