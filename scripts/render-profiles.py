#!/usr/bin/env python3
"""Build the whole competitor profiles page from the stored profile files.

Usage: python3 scripts/render-profiles.py <profiles folder> <out.html>
           [--address URL] [--digest-address URL] [--stories-address URL]

Reads every profiles/<competitor-identifier>.md, in the current form (items)
or an older form (prose and tables), and writes one self-contained Claude
page built from the page kit (templates/page-kit/, wrapped by
scripts/page-kit.py): the profiles hub, then one view per profile whose key
is the file name without .md. Signal history and the Working record are
never drawn. No model reads the files, so a large list builds in seconds.

A run uses it when page-version.py says the profiles page is OLD, and may
use it for every republish (operating-rules.md section 11). With --address
the page's own address goes in data-address, so Copy link works at once.
Run the parity check on each view afterwards. Exit 0 when the page is
written, 2 when the folder or the kit cannot be read.
"""
import datetime
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
EMO=r'[\U0001F300-\U0001FAFF☀-➿⬆⬇⭐✅❌◽◾️‍]'
def strip_emoji(t): return re.sub(EMO+r'\s*','',t).strip()
def esc(t): return html.escape(t,quote=False)
def inline(t,bold=False):
    t=esc(t)
    t=re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',lambda m:'<a href="%s" target="_blank" rel="noopener">%s</a>'%(m.group(2),m.group(1)),t)
    t=re.sub(r'\*\*(.+?)\*\*',(r'<b class="lab">\1</b>' if bold else r'\1'),t)
    t=re.sub(r'(?<![\w*])\*([^*]+)\*(?!\w)',r'\1',t)
    t=t.replace('\\','')
    return strip_emoji(t) if re.search(EMO,t) else t
TI={'Implement':('i-impl-a','Implement'),'Talk':('i-talk','Talk')}
def marker(line):
    """Return (ti, threat) found in a stored marker line, or (None,None)."""
    ti=None;th=None
    m=re.search(r'(Implement|Talk)\b',line)
    if m and re.search(r'(🔧|🗣)',line): ti=m.group(1)
    m=re.search(r'(High|Moderate|Low) (\d)/5',line)
    if m: th=(m.group(1),m.group(2))
    return ti,th
def ti_html(ti): ic,w=TI[ti]; return '<span class="ti"><svg class="ic"><use href="#%s"/></svg>%s</span>'%(ic,w)
DOT={'High':'h','Moderate':'m','Low':'l'}
def threat_html(th): return '<span><i class="dot %s"></i>%s threat %s</span>'%(DOT[th[0]],th[0],th[1])
def meta(ti,th,story=None):
    parts=[]
    if ti: parts.append(ti_html(ti))
    if th: parts.append(threat_html(th))
    if story: parts.append('<span class="st"><svg class="ic"><use href="#i-story"/></svg><span class="sn" data-full="%s">%s</span></span>'%(esc(story),esc(story)))
    return '<div class="meta">%s</div>'%''.join(parts) if parts else ''
CERT={'Confirmed':'Confirmed: we are confident this is accurate, whoever said it.','Reported':'Reported: credible, but not fully verified yet.','Inferred':'Inferred: our own reading, not stated by a source.'}
def cert_html(w): return '<span class="tip" tabindex="0"><u>%s</u><span class="pop">%s</span></span>'%(w,CERT[w])
def is_source(line): return bool(re.match(r'\s*\[(Self-declared|Independent)',line))
def dfmt(g):
    g=g.strip(' ,.')
    if not re.match(r'[a-z]',g): g='dated '+g
    return g[0].upper()+g[1:]+'.'
def source_line(read,line,extra_cert=None):
    """'[Origin], [Name](url), dated X, and [Name2](url2), a rendering of Y, dated Z. Note.' -> I3 markup + note.
    Each link gets the description and date written after it as its tooltip; text before the first link joins it."""
    origins=re.findall(r'\[(Self-declared|Independent[^\]]*)\]',line)
    body=re.sub(r'\[(Self-declared|Independent[^\]]*)\]','',line)
    cert=None
    for w in ('Confirmed','Reported','Inferred'):
        if re.search(r'\b%s\b'%w,body): cert=w
    cert=cert or extra_cert
    body=strip_emoji(re.sub(r'\b(Confirmed|Reported|Inferred)\b','',body))
    L=list(re.finditer(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',body))
    DT=r'((?:dated|listed|shown as|first published|published)\s[^.]*?\d{4}|^[\s,]*(?:(?:%s)\s)?(?:\d{1,2},\s)?\d{4}(?=\.?\s*$))'%'|'.join(MONTHS)
    spans=['<span>Read %s</span>'%read] if read else []
    if not re.search(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',body) and origins:
        # plain sources (no links): each origin with its own source, the source's own date in its tooltip
        parts=re.split(r'\[(Self-declared|Independent[^\]]*)\]',line)[1:]
        note=''
        for o,seg in zip(parts[0::2],parts[1::2]):
            c=None
            for w in ('Confirmed','Reported','Inferred'):
                if re.search(r'\b%s\b'%w,seg): c=w
            if 'verified' in o: c=c or 'Confirmed'
            seg=strip_emoji(re.sub(r'\b(Confirmed|Reported|Inferred)\b','',seg)).strip(' ,')
            m=re.search(r',?\s*((?:\d{1,2}(?: and \d{1,2})?\s)?(?:%s)\s\d{4}|(?:%s)\s\d{1,2},\s\d{4})\.?'%('|'.join(MONTHS),'|'.join(MONTHS)),seg)
            src=seg[:m.start()].strip(' ,.') if m else seg.strip(' ,.')
            if m: note+=' '+seg[m.end():].strip(' ,.')
            spans.append('<span>%s%s</span>'%(esc(o.split(',')[0]),('&nbsp;'+cert_html(c)) if c else ''))
            if src: spans.append('<span>%s</span>'%(('<span class="tip" tabindex="0"><u>%s</u><span class="pop">Dated %s.</span></span>'%(inline(src[:1].upper()+src[1:]),esc(m.group(1)))) if m else inline(src[:1].upper()+src[1:])))
        note=re.sub(r'\s+',' ',note).strip(' ,.')
        return '<div class="src">%s</div>'%''.join(spans), note
    for i,o in enumerate(origins or ['']):
        o=o.split(',')[0]
        if o or cert: spans.append('<span>%s%s</span>'%(esc(o),('&nbsp;'+cert_html(cert)) if (cert and i==len(origins or [''])-1) else ''))
    note=''
    if not L:
        t=re.sub(r'^[\s,.]+','',body).strip()
        m=re.search(DT,t)
        if m:
            src=t[:m.start()].strip(' ,'); note=t[m.end():].strip(' ,.')
            if src: spans.append('<span>%s</span>'%inline(src))
        else: note=t
    pre=re.sub(r'^[\s,.]+','',body[:L[0].start()]).strip() if L else ''
    for i,m in enumerate(L):
        seg=body[m.end():(L[i+1].start() if i+1<len(L) else len(body))]
        d=re.search(DT,seg)
        desc=(seg[:d.start()] if d else seg) if i+1<len(L) or d else ''
        desc=re.sub(r'^[\s,]+|[\s,]+$','',re.sub(r'[\s,]*\band\s*$','',desc))
        if i==len(L)-1: note=(seg[d.end():] if d else seg)
        tip=' '.join(x for x in [desc[:1].upper()+desc[1:]+'.' if desc else '', dfmt(d.group(1)) if d else ''] if x)
        a='<a href="%s" target="_blank" rel="noopener">%s</a>'%(m.group(2),esc(m.group(1)))
        lead=(inline(pre)+' ') if (i==0 and pre) else ''
        spans.append('<span>%s%s</span>'%(lead,'<span class="tip" tabindex="0">%s<span class="pop">%s</span></span>'%(a,esc(tip)) if tip else a))
    note=re.sub(r'^[\s,.:;]+|[\s,]+$','',note); note=re.sub(r'\s+',' ',note)
    if note and L and re.search(r'\bdate\b',note) and len(note)<60 and spans and '</span></span></span>' in spans[-1]:
        spans[-1]=spans[-1].replace('</span></span></span>',' '+esc(note[:1].upper()+note[1:]).rstrip('.')+'.</span></span></span>',1); note=''
    if note and (not re.search(r'[a-z]{3}',note) or re.match(r'on the date$',note) or re.fullmatch(r'(%s )?\d{4}\.?'%'|'.join(MONTHS),note)): note=''
    return '<div class="src">%s</div>'%''.join(spans), note
def details(note):
    return '<details class="dt"><summary>Details</summary><p>%s</p></details>'%inline(note) if note else ''
MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December']
def parse_date(t):
    m=re.search(r'(%s) (\d{1,2}), (\d{4})'%'|'.join(MONTHS),t)
    if m: return datetime.date(int(m.group(3)),MONTHS.index(m.group(1))+1,int(m.group(2)))
    m=re.search(r'(\d{1,2}) (%s) (\d{4})'%'|'.join(MONTHS),t)
    return datetime.date(int(m.group(3)),MONTHS.index(m.group(2))+1,int(m.group(1))) if m else None
def short(d): return '%d %s'%(d.day,MONTHS[d.month-1][:3])
def long(d): return '%d %s %d'%(d.day,MONTHS[d.month-1],d.year)

def plural1(h):
    """'1 signals' -> '1 signal' on every page."""
    return re.sub(r'(?<![\d.,])\b1 (signal|stor|competitor|edition|item)(ies|s)\b', lambda m: '1 ' + m.group(1) + ('y' if m.group(1) == 'stor' else ''), h)
def kitfix(h):
    h = plural1(h)
    """Component rules applied to every page: source paragraphs are I3 source lines; a callout-only section joins the one above."""
    def src(mo):
        parts=re.split(r' · (?![^<]*</span>)',mo.group(1))
        return '<div class="src">%s</div>'%''.join('<span>%s</span>'%x for x in parts)
    h=re.sub(r'<p>(<span class="g">(?:Self-declared|Independent)</span>.*?)</p>',src,h)
    # a callout-only section joins the one above only when that one is also a callout-only section (Do not fight here under Where we win)
    h=re.sub(r'(<section class="sec"[^>]*><div class="fu[^"]*"(?:(?!<section).)*?</section>)<section class="sec"( id="[^"]*")?>(?=<div class="fu)',lambda mo:mo.group(1)+'<section class="sec join"%s>'%(mo.group(2) or ''),h,flags=re.S)
    def sysu(mo):
        t=mo.group(1)
        if 'class="u"' in t: return mo.group(0)
        return '<p class="sys">%s</p>'%''.join('<span class="u">%s</span>'%x for x in t.split('<span class="vr"></span>'))
    h=re.sub(r'<p class="sys">(.*?)</p>',sysu,h)
    h=re.sub(r'<div class="(?:meta[^"]*|src)">.*?</div>|<p class="sys">.*?</p>',lambda mo:sdate(mo.group(0)),h)
    return h
_M='January|February|March|April|May|June|July|August|September|October|November|December'
def sdate(t):
    """One date style in meta and source lines: 10 Sep 2026."""
    t=re.sub(r'\b(%s) (\d{1,2}) to (\d{1,2}), (\d{4})'%_M,lambda m:'%s to %s %s %s'%(m.group(2),m.group(3),m.group(1)[:3],m.group(4)),t)
    t=re.sub(r'\b(%s) (\d{1,2}), (\d{4})'%_M,lambda m:'%s %s %s'%(m.group(2),m.group(1)[:3],m.group(3)),t)
    t=re.sub(r'\b(\d{1,2}) (%s) (\d{4})'%_M,lambda m:'%s %s %s'%(m.group(1),m.group(2)[:3],m.group(3)),t)
    return t

VER='v'+json.load(open(os.path.join(ROOT,'.claude-plugin','plugin.json')))['version']; BY='By a run with the operator'
REPO='https://github.com/chagoz/competitive-intelligence'
LINKS={'digest':'[digest page address]','profiles':'[profiles page address]','stories':'[stories page address]'}
def hdr(active,latest=''):
    """The shared header, as the working pages in docs/examples/ draw it: brand, the page links, then Copy link.
    Sharing and exporting are Claude's own (its ••• menu), so the header holds no Share menu and no PDF button."""
    def href(k):
        if k==active:
            return '#'
        return LINKS[k]+('#'+latest if k=='digest' and latest else '')
    nav=''.join('<a%s href="%s">%s</a>'%(' class="on"' if k==active else '', href(k), w) for k,w in (('digest','Latest edition'),('profiles','Competitors'),('stories','Stories')))
    home='#' if active=='digest' else LINKS['digest']
    return ('<div class="hdr"><a class="brand" href="%s" style="text-decoration:none"><svg class="ic" viewBox="0 0 16 16"><use href="#i-radar"/></svg>Competitive intelligence</a><span class="nav">%s</span>'
     '<span class="acts"><span class="tip" data-act="link" aria-label="Copy link" role="button" tabindex="0"><svg class="ic"><use href="#i-link"/></svg><span class="pop">Copy link</span></span></span></div>')%(home,nav)
def foot(log):
    return '<footer class="foot"><p><svg class="ic"><use href="#i-ok"/></svg>%s</p><p class="cr"><span>Made with Competitive Intelligence %s, an open source system</span><span class="lk"><a href="%s/blob/main/LICENSE" target="_blank" rel="noopener">License</a><span class="vr"></span><a href="%s" target="_blank" rel="noopener">See it on GitHub</a></span></p></footer>'%('<span class="vr"></span>'.join(log),VER,REPO,REPO)


CP = '<button class="cp" aria-label="Copy"><svg><use href="#i-copy"/></svg></button>'
GRP = {1: '1 · Direct', 2: '2 · Adjacent', 3: '3 · Partners and influencers', 4: '4 · Emerging and niche', 5: '5 · Alternatives'}
GAPW = r'(not scanned|could not be read|not checked|not re-read|stopped|missing|not confirmed|unverified|returned 404|Coverage gap)'

def reader(t):
    """The stored words, every one: the page draws what the file says (Signal history and the Working record are left out by section, never by word)."""
    return t.strip()
def tok(m):
    w = strip_emoji(m.group(1)).strip()
    if w in ('Talk', 'Implement'): return tib(w)
    if w in CERT: return '<span class="tip" tabindex="0"><u>%s</u><span class="pop">%s</span></span>' % (w, CERT[w])
    return '<span class="g">%s</span>' % esc(w)
def pin(t, bold=False):
    return re.sub(r'`([^`]+)`', tok, inline(reader(t), bold))
def slug(n): return re.sub(r'[^a-z]+', '-', n.lower()).strip('-')
def iso(t):
    t = t.strip()
    for f in ('%Y-%m-%d', '%B %d, %Y'):
        try: return datetime.datetime.strptime(t, f).date()
        except ValueError: pass
    return None
def tib(t): return ti_html(t).replace('<span class="ti">','<b class="ti">').replace('</span>','</b>')
def tword(n): return 'High' if n >= 4 else ('Moderate' if n == 3 else 'Low')
def gl(t, alert=None):
    t = reader(t)
    if not t.strip(' *'): return ''
    if alert is None: alert = bool(re.search(GAPW, t, re.I))
    return '<p class="gl"><svg class="ic"><use href="#i-%s"/></svg>%s</p>' % ('alert' if alert else 'info', pin(t))
def ital(t):
    t = t.strip(); return t.startswith('*') and t.endswith('*') and not t.startswith('**')

def src_line(read, origin, cert, links, dated=None, plain=None):
    sp = []
    if read: sp.append('<span>Read %s</span>' % read)
    if origin or cert:
        sp.append('<span>%s%s</span>' % (esc(origin or ''), ('&nbsp;' + cert_html(cert)) if cert else ''))
    for n, u in links:
        a = '<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, esc(n))
        sp.append('<span><span class="tip" tabindex="0">%s<span class="pop">%s</span></span></span>' % (a, esc(dated)) if dated else '<span>%s</span>' % a)
    if plain and not links: sp.append('<span><span class="tip" tabindex="0"><u>%s</u><span class="pop">%s</span></span></span>' % (inline(plain), esc(dated)) if dated else '<span>%s</span>' % inline(plain))
    return '<div class="src">%s</div>' % ''.join(sp) if sp else ''
def details(note):
    note = reader(note or '')
    return '<details class="dt"><summary>Details</summary><p>%s</p></details>' % pin(note) if note else ''
def links_of(t): return re.findall(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', t)
def origin_cert(t):
    o = re.search(r'`(Self-declared|Independent)`', t); c = re.search(r'(Confirmed|Reported|Inferred)', t)
    return (o.group(1) if o else None), (c.group(1) if c else None)
def ti_of(t):
    m = re.search(r'(🔧 Implement|🗣️ Talk|Implement|Talk)', t)
    return ('Implement' if 'Implement' in m.group(1) else 'Talk') if m else None

def sec(sid, title, sub, body):
    return '<section class="sec" id="%s"><p class="eyebrow">%s</p>%s%s</section>' % (sid, esc(title), ('<p class="sub">%s</p>' % esc(sub)) if sub else '', body)

# ---------- item store format ----------
def item_fields(block):
    f = {}; body = []
    for l in block:
        m = re.match(r'^- (Read|Dated|Threat|Talk/Implement|Origin|Certainty|Sources|Note|Verdict|Story|Quote|Previously|Reading|Status|Evidence|Distance|Sharpest): (.*)$', l)
        if m: f[m.group(1)] = m.group(2).strip()
        elif l.strip(): body.append(l.strip())
    return f, ' '.join(body)
def item_src(f, read=True):
    r = iso(f.get('Read', '')) if read else None; d = iso(f.get('Dated', ''))
    return src_line(('%s %d' % (short(r), r.year)) if r else None, f.get('Origin'), f.get('Certainty'), links_of(f.get('Sources', '')),
                    ('Dated ' + long(d)) if d else None, plain=f.get('Sources'))
def item_meta(f):
    th = re.match(r'(High|Moderate|Low) (\d)', f.get('Threat', ''))
    return meta(f.get('Talk/Implement') if f.get('Talk/Implement') in ('Talk', 'Implement') else None, (th.group(1), th.group(2)) if th else None, f.get('Story'))
def item_blocks(lines):
    out = []; cur = None; loose = []
    for l in lines:
        if l.startswith('### '):
            cur = [l[4:].strip(), []]; out.append(cur)
        elif cur is not None: cur[1].append(l)
        else: loose.append(l)
    return loose, out
def loose_html(loose):
    h = ''
    bl = [re.sub(r'^- ', '', y.strip()) for y in loose if y.startswith('- ') and not re.match(ITEM_LINE, y)]
    if bl: h += '<ul class="bl">%s</ul>' % ''.join('<li>%s</li>' % inline(x) for x in bl)
    for x in [y.strip() for y in loose if y.strip() and not y.startswith('- ')]:
        if re.match(r'^Threat (stays|up|down)\b', x): h += gl(x, alert=False); continue
        m = re.match(r'^\*\*(.+?):?\*\*:?\s*(.*)$', x)
        if m:
            lab = m.group(1).rstrip(':'); txt = inline(m.group(2)[:1].upper() + m.group(2)[1:])
            kind = 'win' if lab in ('They are good at',) else ('nof' if lab in ('Where they fall short', 'Where they lose') else None)
            if kind: h += '<div class="fu %s cpb">%s<b>%s</b><div class="pt2"><p>%s</p></div></div>' % (kind, CP, esc(lab), txt)
            else: h += '<p class="lab">%s</p><p>%s</p>' % (inline(lab), txt)
            continue
        h += '<p>%s</p>' % inline(x)
    return h
def new_items(lines, kind='I9'):
    loose, items = item_blocks(lines); h = loose_html(loose)  # lines above the first item come first, as stored
    tail = []
    dec = [(t, b) for t, b in items if item_fields(b)[0].get('Status')]
    items = [(t, b) for t, b in items if (t, b) not in dec]
    for t, b in dec:
        f, txt = item_fields(b)
        lab = 'Decided' if f['Status'] == 'Decided' else 'Open decision'  # C4, both drawn
        h += '<div class="fu cpb">%s<b>%s</b>%s%s</div>%s' % (CP, lab, inline(t.rstrip('.') + '.' if txt else t), (' ' + inline(txt)) if txt else '', details(f.get('Note')))
    for t, b in items:
        # a trailing plain line after the bullets ("Threat stays 4") is a section closing line
        last = [x for x in b if x.strip()]
        while last and not last[-1].startswith('- ') and any(y.startswith('- ') for y in last):
            tail.insert(0, last.pop())
        while last and re.match(r'^\*\*[^*]+\*\*', last[-1].strip()): tail.insert(0, last.pop())
        f, txt = item_fields(last)
        if kind == 'I5':
            v = f.get('Verdict', ''); vti = ti_of(v); rest = re.sub(r'^(Talk|Implement)[,.]?\s*', '', v)
            oc = '<div class="meta mw"><span>%s%s</span></div>' % (esc(f.get('Origin', '')), ('&nbsp;' + cert_html(f['Certainty'])) if f.get('Certainty') else '')
            h += ('<article class="it v3">%s<div class="v3l"><h4>%s</h4><p>%s</p>%s</div><div class="v3r"><p class="eyebrow"><span class="tip" tabindex="0"><u>Our reading</u><span class="pop">What we conclude from the evidence, not what they say.</span></span></p>'
                  '<p class="v3w">%s</p><p class="v3s">%s</p></div>%s</article>') % (CP, inline(t), inline(txt), oc, tib(vti) if vti else '', inline(rest[:1].upper() + rest[1:]),
                  '<details class="dt"><summary>Details</summary>%s%s</details>' % (('<p>%s</p>' % inline(f['Note'])) if f.get('Note') else '', item_src(f)))
        else:
            h += '<article class="it ln">%s<h4>%s</h4>%s%s%s%s</article>' % (CP, inline(t), item_meta(f), ('<p>%s</p>' % inline(txt)) if txt else '', item_src(f), details(f.get('Note')))
    for x in tail: h += loose_html([x]) if x.strip().startswith('**') else gl(x.strip('*'))
    return loose, h
def bet_items(lines):
    """Bets reading in the item form: one it bet card per bet, the labelled parts as p.lab, What it means for us as a C1 block."""
    loose, items = item_blocks(lines); h = loose_html(loose)
    for t, b in items:
        f, _ = item_fields(b); parts = []; cur = None
        for l in b:
            if re.match(r'^- \w[\w/ ]*: ', l): continue
            m = re.match(r'^\*\*(.+?):?\*\*:?\s*(.*)$', l.strip())
            if m: cur = [m.group(1), [m.group(2)] if m.group(2) else []]; parts.append(cur)
            elif l.strip() and cur: cur[1].append(l.strip())
        tags = ''.join('<span>%s</span>' % esc(f[k]) for k in ('Evidence', 'Distance') if f.get(k))
        body = ''
        for lab, txt in parts:
            if lab == 'What it means for us': body += '<div class="fu cpb">%s<b>%s</b>%s</div>' % (CP, esc(lab), inline(' '.join(txt)))
            else: body += '<p class="lab">%s</p><p>%s</p>' % (esc(lab), inline(' '.join(txt)))
        h += '<article class="it bet">%s<h4>%s</h4>%s%s</article>' % (CP, inline(t), ('<div class="meta mw">%s</div>' % tags) if tags else '', body)
    return h
def claim_quote(loose):
    f, _ = item_fields(loose); h = ''
    if f.get('Quote'):
        q = f['Quote'].strip('"“”')
        h += '<blockquote class="q">“%s”</blockquote>' % esc(q)
        if f.get('Previously'):
            m = re.match(r'"?(.+?)"?, last seen (\S+)', f['Previously']); d = iso(m.group(2)) if m else None
            mm = re.fullmatch(r'(\d{4})-(\d{2})', m.group(2)) if m else None
            if mm and not d:
                h += '<p class="qn">Their own description. Before: “%s”, last seen %s %s</p>' % (esc(m.group(1).strip('"')), MONTHS[int(mm.group(2)) - 1], mm.group(1)); m = None
            if m: h += '<p class="qn">Their own description. Before: “%s”, last seen %s</p>' % (esc(m.group(1).strip('"')), long(d)) if d else '<p class="qn">Before: %s</p>' % inline(f['Previously'])
    if f.get('Reading'): h += '<p>%s</p>' % inline(f['Reading'])
    return h

# ---------- older prose format ----------
def paras(lines):
    ps = []; cur = []
    for l in lines:
        if not l.strip() or l.strip() == '---':
            if cur: ps.append(cur); cur = []
        else: cur.append(l.rstrip())
    if cur: ps.append(cur)
    return ps
def asides(lines):
    """Split out <aside> blocks: returns (lines without asides, [(title, body lines)])"""
    out = []; got = []; i = 0
    while i < len(lines):
        if lines[i].strip().startswith('<aside'):
            j = i + 1; b = []
            while j < len(lines) and not lines[j].strip().startswith('</aside'): b.append(lines[j]); j += 1
            b = [x for x in b if x.strip() and not re.fullmatch(EMOJI_ONLY, x.strip())]
            t = re.sub(r'^\*\*(.+?)\*\*$', r'\1', b[0].strip()) if b else ''
            got.append((strip_emoji(t), b[1:])); out.append('@@ASIDE%d' % (len(got) - 1)); i = j + 1
        else: out.append(lines[i]); i += 1
    return out, got
EMOJI_ONLY = r'[^\w\s]{1,3}'
def okr_split(b):
    body = []; okr = None
    for x in b:
        if re.match(r'^\W*\*\*OKR', x.strip()) or x.strip().startswith('🎯'): okr = strip_emoji(x.replace('**', '')).strip()
        else: body.append(x)
    return body, okr
STANDALONE = []
def callout(t, b):
    if t in ('Where we win', 'Do not fight here') and not getattr(callout, 'raw', False):
        STANDALONE.append((t, b)); return ''
    b, okr = okr_split(b)
    if t in ('Where we win', 'Do not fight here'):
        pts = []; cur = None
        for x in b:
            s = x.strip()
            if ital(s): continue  # section question, the callout has its own label
            m = re.match(r'^\*\*(.+?)\*\*$', s)
            if m: cur = [m.group(1), []]; pts.append(cur)
            elif cur: cur[1].append(s)
            else: pts.append(['', [s]])
        inner = ''.join('<div class="pt2">%s<p>%s</p></div>' % (('<p class="lab">%s</p>' % inline(l)) if l else '', pin(' '.join(p))) for l, p in pts)
        return '<div class="fu %s cpb">%s<b>%s</b>%s%s</div>' % ('win' if t == 'Where we win' else 'nof', CP, t, inner, ('<span class="okr">%s</span>' % inline(okr)) if okr else '')
    txt = ' '.join(pin(x.strip()) for x in b if not ital(x.strip()))
    lab = "What's for us" if t == 'So what for us' else t
    return '<div class="fu cpb">%s<b>%s</b>%s%s</div>' % (CP, esc(lab), txt, ('<span class="okr">%s</span>' % inline(okr)) if okr else '')
def old_line_item(p):
    """'**October 5, 2026.** text `Origin` `cert` [link](url)' -> I9 item"""
    t = ' '.join(p)
    m = re.match(r'^\*\*(.+?)\*\*\s*(.*)$', t); when, rest = (m.group(1).rstrip('.'), m.group(2)) if m else (None, t)
    o, c = origin_cert(rest)
    k = re.search(r'`(Self-declared|Independent)`', rest)
    body, tail = (rest[:k.start()], rest[k.start():]) if k else (rest, '')
    ln = links_of(tail) or ([] if k else links_of(rest))
    if not k: body = re.sub(r'\s*\[[^\]]+\]\([^)]+\)\s*$', '', body)
    body = re.sub(r'\s+', ' ', re.sub(r'`[^`]*`', '', body)).strip()
    d = iso(when) if when else None
    sl_ = src_line(None, o, c, ln, ('Dated ' + long(d)) if d else None)
    if when: sl_ = sl_.replace('<div class="src">', '<div class="src"><span>%s</span>' % esc(long(d) if d else when), 1) if sl_ else '<div class="src"><span>%s</span></div>' % esc(when)
    return '<article class="it ln">%s<p>%s</p>%s</article>' % (CP, pin(body), sl_)
def cells(r): return [c.strip() for c in r.strip().strip('|').split('|')]
def old_table_items(rows, claim=False):
    h = ''
    for r in rows:
        c = cells(r)
        if len(c) < 4: continue
        what, source, oc, note = c[0], c[1], c[2], c[3]
        o, ce = origin_cert(oc); ti = ti_of(note) if claim else None
        note2 = (re.sub(r'^`[^`]*`\.?\s*', '', note) if note.count('`') == 2 else note).strip() if claim else note
        ln = links_of(source); plain = re.sub(r'\[[^\]]+\]\([^)]+\)', '', source).strip(' ,')
        s = src_line(None, o, ce, ln, None, plain=source if not ln else None)
        if claim:
            h += '<tr><td>%s%s%s</td><td>%s</td></tr>' % (inline(what), s, details(note2), tib(ti) if ti else '')
        else:
            h += '<article class="it ln">%s<p>%s</p>%s%s</article>' % (CP, inline(what), s, details(note))
    if claim and h: h = '<table class="tb clm"><thead><tr><th>What they say</th><th>Talk or Implement</th></tr></thead><tbody>%s</tbody></table>' % h
    return h
def old_section(name, lines, A):
    """Render one older-format section body."""
    h = ''; sub = None; i = 0
    ps = paras(lines)
    for p in ps:
        s = ' '.join(p).strip()
        if s.startswith('@@ASIDE'):
            t, b = A[int(s[7:])]
            h += callout(t, b); continue
        if ital(s) and sub is None and s.endswith('?*'): sub = s.strip('*'); continue
        if ital(s) and re.match(r'^\*(Latest|Most recent|Older)', s): continue  # pointer to the Working record
        if p[0].startswith('|'):
            rows = [x for x in p if x.startswith('|')][2:]
            h += old_table_items(rows, claim=(name == 'What they claim')); continue
        if p[0].startswith('>'):
            q = [re.sub(r'^>\s?', '', x).strip() for x in p]; q = [x for x in q if x]
            m = re.match(r'^\*\*(.+?)\*\*$', q[0])
            if m and m.group(1) == 'Positioning':
                h += '<article class="it ln">%s<h4>Positioning</h4>%s</article>' % (CP, ''.join('<p>%s</p>' % pin(x) for x in q[1:]))
            else: h += '<article class="it ln">%s%s</article>' % (CP, ''.join('<p>%s</p>' % pin(x, bold=True) for x in q))
            continue
        if all(re.match(r'^\s*[-*] ', x) for x in p):
            h += '<ul class="bl">%s</ul>' % ''.join('<li>%s</li>' % pin(re.sub(r'^\s*[-*] ', '', x)) for x in p); continue
        if p[0].startswith('### '):
            h += '<p class="lab">%s</p>%s' % (inline(p[0][4:].strip('* ')), ''.join('<p>%s</p>' % pin(x) for x in p[1:])); continue
        if ital(s): h += gl(s.strip('*')); continue
        if any(re.match(r'^`(Self-declared|Independent)`', x.strip()) for x in p):
            for x in p:
                if re.match(r'^`(Self-declared|Independent)`', x.strip()):
                    h += '<div class="src"><span>%s</span></div>' % pin(x.strip())
                else: h += '<p>%s</p>' % pin(x)
            continue
        if re.match(r'^\*\*[^*]+\*\*\s*\S', s) and name in ('What changed',):
            h += old_line_item(p); continue
        m = re.match(r'^\*\*(.+?)\*\*\s*((?:`[^`]+`\s*)*)$', p[0].strip())
        if m:  # labelled paragraph (Bets reading, Where they touch us)
            tags = re.findall(r'`([^`]+)`', m.group(2))
            mt = '<div class="meta">%s</div>' % ''.join('<span>%s</span>' % esc(x) for x in tags) if tags else ''
            h += '<p class="lab">%s</p>%s<p>%s</p>' % (inline(m.group(1)), mt, pin(' '.join(p[1:]))); continue
        h += '<p class="pp">%s</p>' % pin(s)
    return sub, h
SCORE_RE = r'(?:🗣️|🔧)\s*(?:Talk|Implement)\s*·\s*(?:🔴|🟡|⚪)\s*(?:High|Moderate|Low)\s*\d/5\.?'
def raw_inline(t):
    """Inline markdown drawn with its words and marks exactly as stored (emoji kept)."""
    t = re.sub(SCORE_RE + r'(?:\s*·)?', '', t).strip()
    t = esc(t)
    # a word glued to a link ("[Name](url)'s") stays inside the link, so the word is not cut in two
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)((?:\'|’)s\b)?', lambda m: '<a href="%s" target="_blank" rel="noopener">%s%s</a>' % (m.group(2), m.group(1), m.group(3) or ''), t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*([^*]+)\*(?!\w)', r'<i>\1</i>', t)
    t = re.sub(r'`([^`]+)`', r'\1', t)
    return t.replace('\\', '')


def verbatim(lines):
    """A section stored as prose, before the item form: each paragraph, list and quote drawn as stored."""
    h = ''
    for p in paras(lines):
        if p[0].startswith('|'):
            rows = [cells(x) for x in p if x.startswith('|') and not re.match(r'^\s*\|[\s:|-]+\|\s*$', x)]
            if not rows: continue
            h += '<table class="tb"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
                ''.join('<th>%s</th>' % raw_inline(c) for c in rows[0]),
                ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % raw_inline(c) for c in r) for r in rows[1:]))
        elif all(re.match(r'^\s*(?:[-*]|\d+\.) ', x) for x in p):
            tag = 'ol' if re.match(r'^\s*\d+\.', p[0]) else 'ul'
            h += '<%s class="bl">%s</%s>' % (tag, ''.join('<li>%s</li>' % raw_inline(re.sub(r'^\s*(?:[-*]|\d+\.) ', '', x)) for x in p), tag)
        elif p[0].startswith('>'):
            h += '<blockquote class="q">%s</blockquote>' % '<br>'.join(raw_inline(re.sub(r'^>\s?', '', x)) for x in p if re.sub(r'^>\s?', '', x).strip())
        else:
            body = []
            for x in p:
                if re.match(r'^\*?(?:✅|🟠|◽)', x.strip()):  # a line led by a certainty mark is a source line, its words as stored
                    if body: h += '<p>%s</p>' % '<br>'.join(body); body = []
                    h += '<div class="src"><span>%s</span></div>' % raw_inline(x.strip()); continue
                for i, part in enumerate(re.split(r'\*\*Verdict:\*\*\s*', x.strip())):
                    if i:  # the verdict starts its own line, its label bold
                        if body: h += '<p>%s</p>' % '<br>'.join(body); body = []
                        body.append('<b>Verdict</b> ' + raw_inline(part)); continue
                    if part.strip(): body.append(raw_inline(part))
            if body: h += '<p>%s</p>' % '<br>'.join(body)
    return h


def old_reality(lines, A):
    """### title, paragraph(s), > **Verdict: X.** reason -> I5"""
    sub = None; h = ''; pre = []; items = []; cur = None
    for l in lines:
        if l.startswith('### '): cur = [l[4:].strip(), []]; items.append(cur)
        elif cur: cur[1].append(l)
        else: pre.append(l)
    for p in paras(pre):
        s = ' '.join(p)
        if ital(s) and s.endswith('?*'): sub = s.strip('*')
        elif s.startswith('@@ASIDE'):
            t, b = A[int(s[7:])]
            h += callout(t, b)
    for t, b in items:
        body = []; v = None; vr = []; after = []
        for p in paras(b):
            s = ' '.join(p).strip()
            if p[0].startswith('>'):
                q = [re.sub(r'^>\s?', '', x).strip() for x in p]; q = [x for x in q if x]
                m = re.match(r'^\*\*Verdict:\s*(.+?)\*\*\s*(.*)$', q[0])
                if m: v = m.group(1); vr = [m.group(2)] + q[1:]
                else: body.append(' '.join(q))
            elif s.startswith('@@ASIDE'): after.append(s)
            else: body.append(s)
        vti = ti_of(v or ''); vs = strip_emoji(re.sub(r'^\W*(Implement|Talk)\W*', '', v or '')).rstrip('.')
        h += ('<article class="it v3">%s<div class="v3l"><h4>%s</h4>%s</div><div class="v3r"><p class="eyebrow"><span class="tip" tabindex="0"><u>Our reading</u><span class="pop">What we conclude from the evidence, not what they say.</span></span></p>'
              '<p class="v3w">%s</p><p class="v3s">%s</p></div>%s</article>') % (CP, inline(t), ''.join('<p>%s</p>' % pin(x) for x in body),
              tib(vti) if vti else '', pin((vs[:1].upper() + vs[1:]) if vs else ''), details(' '.join(x for x in vr if x)))
        for s in after:
            t2, b2 = A[int(s[7:])]
            h += callout(t2, b2)
    return sub, h

NAMES = {'At a glance': None, 'What they are': None, 'Latest moves': 'What changed', 'What changed': 'What changed', 'Bets reading': 'Bets reading',
         'What they claim': 'What they claim', "What they actually do": 'What they actually do', "What's actually true": 'What they actually do',
         'Reality check': 'Reality check', 'Where they touch us': 'Where they touch us', 'What would change the picture': 'What would change the picture',
         'The partnership angle': 'The partnership angle', 'Open questions': 'Open questions', 'Signal history': None}
ORDER = ['What changed', 'Reality check', 'What they claim', 'What they actually do', 'Bets reading', 'Where they touch us', 'The partnership angle', 'What would change the picture', 'Open questions']

# A profile's frontmatter keys are the contract's field names or the same names in snake_case
# (docs/data-contract.md, Fields per collection): read both as the contract names.
FIELDS = ['Name', 'AI-native', 'Category', 'Evidence sources', 'Last updated', 'LinkedIn', 'Talk/Implement',
          'Threat score', 'Group', 'Group rationale', 'Tracked Employees', 'Website', 'Deals lost', 'Real threat',
          'Latest signal on', 'Latest signal', 'Latest signal graded', 'Tier', 'Tier rationale']
def score(v):
    """The threat score as a number, whatever the store writes around it, such as '🟡 Moderate 3'. None set reads 0."""
    m = re.search(r'\d+', v or '')
    return int(m.group()) if m else 0
def snake(k):
    return re.sub(r'[^a-z0-9]+', '_', k.lower()).strip('_')
SNAKE = {snake(f): f for f in FIELDS}
def canon(F):
    out = {}
    for k, v in F.items():
        out[SNAKE.get(snake(k), k)] = v
    return out

def parse(path):
    raw = open(path, encoding='utf-8').read(); L = raw.split('\n'); F = {}; k = 0
    newfmt = L[0].strip() == '---'
    if newfmt:
        k = 1
        while L[k].strip() != '---':
            m = re.match(r'^"([^"]+)":\s*(.*)$', L[k]) or re.match(r'^([^":][^:]*?):\s*(.*)$', L[k])
            if m: F[m.group(1)] = m.group(2).strip().strip('"')
            k += 1
        k += 1; F = canon(F); name = F['Name']
        if 'Group' not in F and 'Tier' in F:  # a profile not migrated yet still shows its group
            t = re.match(r'^(?:Tier\s+)?([1-5])\b', F['Tier'].strip())
            F['Group'] = GRP.get(int(t.group(1)), '') if t else F['Tier']
            F.setdefault('Group rationale', F.get('Tier rationale', ''))
    else:
        name = L[0][2:].strip(); k = 1
        while k < len(L) and not L[k].startswith('## '):
            m = re.match(r'^([A-Za-z/ -]+): (.*)$', L[k])
            if m: F[m.group(1).strip()] = m.group(2).strip()
            k += 1
        F['Group'] = GRP.get(int(F.get('Tier', '1') or 1), '')
        F['Group rationale'] = F.get('Tier rationale', '')
    latest = None
    for l in L[k:]:
        m = re.match(r'^\| (\d{4}-\d{2}-\d{2}) \| (?!Threat score)', l)
        if m:
            d = iso(m.group(1))
            if d and (latest is None or d > latest): latest = d
    body = []
    for l in L[k:]:
        if l.startswith('#### ') or re.match(r'^#{2,4} \W*(Signal history|\**Working record)', l): break
        body.append(l)
    body, A = asides(body)
    secs = {}; cur = None; pre = []
    for l in body:
        if l.startswith('## '):
            n = strip_emoji(l[3:].strip()); cur = n; secs[cur] = []
        elif cur: secs[cur].append(l)
        else: pre.append(l)  # reader lines above the first section, such as a scan note: drawn first, as stored
    return dict(name=name, F=F, secs=secs, A=A, new=newfmt, latest=latest, pre=pre)

def pre_html(P):
    """The lines a profile stores above its first section, drawn as stored, in a section of their own before the others."""
    if not any(x.strip() and x.strip() != '---' for x in P.get('pre', [])): return ''
    return '<section class="sec">%s</section>' % ''.join(x if k == 'h' else x[1] for k, x in prose_body(P['pre'], P['A']))
def tiword(v):
    """Talk or Implement as stored, whatever marker the store writes in front of the word ('🔧 Implement')."""
    v = strip_emoji(v or '')
    return 'Implement' if v.startswith('Impl') else ('Talk' if v.startswith('Talk') else None)

def glance(P):
    """What they are (lede) and the extra facts from the older 'At a glance' section."""
    F = P['F']; s = P['secs']
    if P['new']:
        return ' '.join(x.strip() for x in s.get('What they are', []) if x.strip()), [], [], ''
    lede = ''; facts = []; deal = ''; notes = []; lab = None
    for p in paras(s.get('At a glance', [])):
        t = ' '.join(p)
        if t.startswith('@@ASIDE'): continue
        m = re.match(r'^\*\*Deals lost to them:\*\*\s*(.*)', p[-1]) if len(p) > 1 else None
        if p[0].strip() == '**What they are**':
            rest = p[1:]
            if rest and rest[-1].startswith('**Deals lost to them:**'): deal = re.sub(r'^\*\*Deals lost to them:\*\*\s*', '', rest[-1]); rest = rest[:-1]
            lede = ' '.join(rest); continue
        if t.startswith('**Deals lost to them:**'): deal = re.sub(r'^\*\*Deals lost to them:\*\*\s*', '', t); continue
        m = re.match(r'^\*\*(.+?)\*\*$', p[0].strip())
        if m: facts.append((m.group(1), ' '.join(p[1:]))); continue
        if ital(t): notes.append(t.strip('*')); continue
    return lede, facts, notes, deal

ITEM_LINE = r'^- (Read|Dated|Origin|Certainty|Sources|Talk/Implement|Threat|Evidence|Distance|Verdict|Status|Story|Note|Quote|Previously|Reading|Sharpest): '
def item_form(P):
    """A profile in the item form holds item lines (- Read:, - Origin: ...). Anything else is stored as prose."""
    return P['new'] and any(re.match(ITEM_LINE, l) for ls in P['secs'].values() for l in ls)

def aside_html(t, b):
    """An aside of the prose form: titled block, its words as stored."""
    if t in ('Where we win', 'Do not fight here'):
        pts = []; cur = None; sub = ''
        for x in [y for y in b if y.strip()]:
            s = x.strip(); m = re.match(r'^\*\*(.+?)\*\*$', s)
            if ital(s) and not pts and not sub: sub = s.strip('*'); continue
            if m: cur = [m.group(1), []]; pts.append(cur)
            elif cur: cur[1].append(s)
            else: pts.append(['', [s]])
        inner = ''.join('<div class="pt2">%s%s</div>' % (('<p class="lab">%s</p>' % raw_inline(l)) if l else '', verbatim(p)) for l, p in pts)
        return '<div class="fu %s cpb">%s<b>%s</b>%s%s</div>' % ('win' if t == 'Where we win' else 'nof', CP, t, ('<p class="sub">%s</p>' % esc(sub)) if sub else '', inner)
    return '<div class="fu cpb">%s<b>%s</b>%s</div>' % (CP, raw_inline(t), verbatim(b))

def prose_body(lines, A):
    """A section of the prose form, drawn as stored: ### titles, paragraphs, lists, tables, quotes and asides.
    Where we win and Do not fight here open their own section, as in the item form."""
    parts = []; cur = []
    def flush():
        if cur: parts.append(('h', verbatim(cur))); cur.clear()
    for l in lines:
        if l.startswith('### '):
            flush(); parts.append(('h', '<h4>%s</h4>' % raw_inline(l[4:].strip()))); continue
        m = re.match(r'^@@ASIDE(\d+)$', l.strip())
        if m:
            flush(); t, b = A[int(m.group(1))]
            parts.append(('own' if t in ('Where we win', 'Do not fight here') else 'h', (t, aside_html(t, b)) if t in ('Where we win', 'Do not fight here') else aside_html(t, b))); continue
        cur.append(l)
    flush()
    return parts

def prose_view(P, sl):
    """The profile view of a profile stored as prose: every field and every reader line drawn as stored."""
    F = P['F']; name = P['name']
    sc = score(F.get('Threat score', '')); ti = tiword(F.get('Talk/Implement', ''))
    up = iso(F.get('Last updated', '')); grp = F.get('Group', '')
    head = ('<a class="back" href="#" style="text-decoration:none"><svg class="ic flip"><use href="#i-arrow"/></svg>Competitors</a>'
            '<p class="t52">%s</p>%s<p class="sys"><span class="u"><svg class="ic"><use href="#i-ok"/></svg>Last scan %s</span></p>') % (
            esc(name), meta(ti, (tword(sc), str(sc)) if sc else None), '%s %d' % (short(up), up.year) if up else 'date not stored')
    wta = P['secs'].get('What they are')
    if wta:
        h = ''
        for p_ in paras(wta):
            m = re.match(r'^@@ASIDE(\d+)$', p_[0].strip())
            if m: h += aside_html(*P['A'][int(m.group(1))]); continue
            h += '<p>%s</p>' % '<br>'.join(raw_inline(x.strip()) for x in p_)
        head += '<div class="lede0 r-lede">%s</div>' % h
    facts = []
    for k, v in F.items():
        if k in ('Name', 'Threat score', 'Talk/Implement') or not v.strip(): continue
        v = v.replace('\\"', '"')
        if k in ('Website', 'LinkedIn') and re.match(r'^https?://', v): dd = '<a href="%s" target="_blank" rel="noopener">%s</a>' % (esc(v), esc(v))
        else: dd = raw_inline(v)
        facts.append('<dt>%s</dt><dd>%s</dd>' % (esc(k), dd))
    head += '<dl class="facts">%s</dl>' % ''.join(facts)
    out = [pre_html(P)] if pre_html(P) else []; rail = []
    for key, lines in P['secs'].items():
        if key in ('What they are', 'Signal history'): continue
        sid = sl + '--' + slug(key); cur = ''
        opened = False
        if key in ('Where we win', 'Do not fight here'):
            out.append('<section class="sec" id="%s">%s</section>' % (sid, aside_html(key, lines))); rail.append('<a data-to="%s">%s</a>' % (sid, esc(key))); continue
        for kind, x in prose_body(lines, P['A']):
            if kind == 'own':
                if opened or cur: out.append(sec(sid, key, None, cur)); rail.append('<a data-to="%s">%s</a>' % (sid, esc(key))); cur = ''
                t, hh = x; sid2 = sl + '--' + slug(t)
                out.append('<section class="sec" id="%s">%s</section>' % (sid2, hh)); rail.append('<a data-to="%s">%s</a>' % (sid2, esc(t)))
                key = None; continue
            cur += x
        if key is not None:
            out.append(sec(sid, key, None, cur or gl('Nothing to report this time', alert=False))); rail.append('<a data-to="%s">%s</a>' % (sid, esc(key)))
        elif cur.strip():
            out.append('<section class="sec">%s</section>' % cur)
    if not out: out.append('<section class="sec" hidden></section>')  # the top of the view ends where the sections start
    railh = '<aside class="rail"><p class="eyebrow ink">On this page</p>%s</aside>' % ''.join(rail)
    return '<div class="view" data-view="%s" hidden><div class="ed"><div class="main">%s%s</div>%s</div></div>' % (sl, head, ''.join(out), railh), dict(
        name=name, slug=sl, score=sc, ti=ti, group=grp, cat=F.get('Category', ''), up=up, latest=P.get('latest'))

def profile_view(P, read_label, key=None):
    if P['new'] and not item_form(P):
        return prose_view(P, key or slug(P['name']))
    F = P['F']; name = P['name']; sl = key or slug(name)
    lede, extra, gnotes, deal = glance(P)
    sc = score(F.get('Threat score', '')); ti = tiword(F.get('Talk/Implement', ''))
    up = iso(F.get('Last updated', ''))
    grp = F.get('Group', '')
    head = ('<a class="back" href="#" style="text-decoration:none"><svg class="ic flip"><use href="#i-arrow"/></svg>Competitors</a>'
            '<p class="t52">%s</p>%s'
            '<p class="sys"><span class="u"><svg class="ic"><use href="#i-ok"/></svg>Last scan %s</span></p>') % (esc(name),
            meta(ti, (tword(sc), str(sc)) if sc else None), '%s %d'%(short(up),up.year) if up else 'date not stored')
    if lede: head += '<p class="lede0 r-lede">%s</p>' % inline(lede)
    facts = [('Category', F.get('Category', '')), ('AI-native', F.get('AI-native', '')), ('Why ' + (grp.split('· ')[-1].lower() if grp else 'tracked'), F.get('Group rationale', ''))]
    if F.get('Real threat'): facts.append(('The real threat', F['Real threat']))
    facts += [(k, v) for k, v in extra]
    dl = F.get('Deals lost') or deal
    if dl: facts.append(('Deals lost', dl))
    if F.get('Website'): facts.append(('Website', '[%s](%s)' % (re.sub(r'^https?://', '', F['Website']), F['Website'])))
    for k in ('LinkedIn', 'Tracked Employees', 'Tracked employees', 'Latest signal on', 'Latest signal', 'Latest signal graded'):
        if F.get(k):
            v = F[k]
            if k == 'Latest signal on' and iso(v): v = long(iso(v))
            facts.append((k[0] + k[1:].lower() if k.startswith('Tracked') else k, v))
    ev = re.sub(r'\s*\([^)]*\.csv\)', '', F.get('Evidence sources', ''))
    if ev: facts.append(('Evidence', ', '.join(dict.fromkeys(x.strip() for x in ev.split(',')))))
    head += '<dl class="facts">%s</dl>' % ''.join('<dt>%s</dt><dd>%s</dd>' % (esc(k), pin(v)) for k, v in facts if v and reader(v))
    for n in gnotes:
        if 'Deal count' in n and (not dl or dl.startswith('Not met')): continue
        head += gl(n)
    out = []; rail = []; STANDALONE.clear()
    s = P['secs']
    for key, lines in s.items():
        disp = NAMES.get(key, key)
        if disp is None: continue
    rendered = {}
    for key, lines in s.items():
        disp = NAMES.get(key, key)
        if disp is None: continue
        if P['new'] and not any(l.startswith('### ') or re.match(r'^- [A-Z][\w/ ]*: ', l) for l in lines):
            if disp in ('Where we win', 'Do not fight here'):
                b = [x for x in lines if x.strip()]
                STANDALONE.append((disp, b)); continue
            rendered[disp] = (None, verbatim(lines)); continue
        if P['new'] and disp not in ('Open questions', 'Where we win', 'Do not fight here', 'Where they touch us', 'The partnership angle', 'What would change the picture') and not any(re.match(ITEM_LINE, l) for l in lines):
            # a section still stored as prose in a profile whose other sections hold items: drawn as stored, as in prose_view
            rendered[disp] = (None, ''.join(x if k == 'h' else x[1] for k, x in prose_body(lines, P['A']))); continue
        if P['new']:
            if disp == 'Open questions':
                qs = [re.sub(r'^\d+\.\s*', '', x).strip() for x in lines if re.match(r'^\d+\.', x)]
                rendered[disp] = (None, '<ol class="oq">%s</ol>' % ''.join('<li>%s</li>' % inline(q) for q in qs)); continue
            if disp in ('Where we win', 'Do not fight here'):
                loose, items = item_blocks(lines); b = []
                for t, bl in items:
                    f, txt = item_fields(bl); b += ['**%s**' % t, txt]
                b += [x for x in loose if x.strip()]
                STANDALONE.append((disp, b)); continue
            if disp == 'Reality check': loose, h = new_items(lines, 'I5'); rendered[disp] = (None, h); continue
            if disp == 'Bets reading': rendered[disp] = (None, bet_items(lines)); continue
            if disp == 'What they claim':
                loose, items = item_blocks(lines); hq = claim_quote(loose); rows = ''
                for t, b in items:
                    f, txt = item_fields(b); fti = f.get('Talk/Implement')
                    dd = iso(f.get('Read', '')) or iso(f.get('Dated', ''))
                    d0 = ('%s %d' % (short(dd), dd.year)) if dd else 'Undated'
                    tt = inline(t) + (('.' if not t.endswith(('.', '?', '!')) else '') + ' ' + inline(txt) if txt else '')
                    rows += '<tr><td><span class="d0">%s</span>%s%s%s</td><td>%s</td></tr>' % (d0, tt, item_src(f, read=False), details(f.get('Note')), tib(fti) if fti in ('Talk', 'Implement') else '')
                if rows: hq += '<table class="tb clm"><thead><tr><th>What they say</th><th>Talk or Implement</th></tr></thead><tbody>%s</tbody></table>' % rows
                rendered[disp] = (None, hq + loose_html([x for x in loose if not re.match(r'^- (Quote|Previously|Reading):', x)])); continue
            loose, h = new_items(lines)
            if disp == 'Where they touch us': h = h.replace('<h4>', '<h4 class="lead">', 1)
            rendered[disp] = (None, h); continue
        if disp == 'Reality check': rendered[disp] = old_reality(lines, P['A']); continue
        rendered[disp] = old_section(disp, lines, P['A'])
    SUB = {'What changed': 'What changed since we last looked.', 'What they claim': 'What they say about themselves, in their own words.',
           'Reality check': 'Where their claims meet what we can verify.', 'What they actually do': 'What we can verify.',
           'Bets reading': 'Where they are heading.', 'Where they touch us': 'How we compare.', 'What would change the picture': 'What would make them more dangerous.',
           'The partnership angle': 'Whether we could work together.', 'Open questions': 'What we do not know yet.'}
    if pre_html(P): out.append(pre_html(P))
    for disp in rendered:  # in the order the profile stores them
        sub, h = rendered[disp]
        if not h.strip():
            h = gl('Nothing to report this time', alert=False)
        sid = sl + '--' + slug(disp)
        out.append(sec(sid, disp, SUB.get(disp, sub), h)); rail.append('<a data-to="%s">%s</a>' % (sid, esc(disp)))
    for t, b in STANDALONE:
        callout.raw = True; h = callout(t, b); callout.raw = False
        sid = sl + '--' + slug(t)
        # insert after Bets reading (or before Open questions / at the end)
        pos = next((i for i, x in enumerate(out) if '--open-questions"' in x), len(out))
        out.insert(pos, '<section class="sec" id="%s">%s</section>' % (sid, h)); rail.insert(pos, '<a data-to="%s">%s</a>' % (sid, esc(t)))
    railh = '<aside class="rail"><p class="eyebrow ink">On this page</p>%s</aside>' % ''.join(rail)
    return '<div class="view" data-view="%s" hidden><div class="ed"><div class="main">%s%s</div>%s</div></div>' % (sl, head, ''.join(out), railh), dict(
        name=name, slug=sl, score=sc, ti=ti, group=grp, cat=F.get('Category', ''), up=up, latest=P.get('latest'))

def hub(rows):
    n = {w: sum(1 for r in rows if r['score'] and tword(r['score']) == w) for w in ('High', 'Moderate', 'Low')}
    last = max(r['up'] for r in rows if r['up'])
    tr = ''
    for r in sorted(rows, key=lambda r: (-r['score'], r['group'], r['name'])):
        th = '<i class="dot %s"></i>%s threat %d' % ({'High': 'h', 'Moderate': 'm', 'Low': 'l'}[tword(r['score'])], tword(r['score']), r['score']) if r['score'] else '<span class="g">Not scored</span>'
        tr += ('<tr><td data-v="%s"><a class="cn" href="#%s">%s</a><span class="d2">%s</span><span class="nar src"><span>%s</span><span>%s</span><span>%s</span></span></td><td data-v="%d">%s</td><td data-v="%s">%s</td><td class="g" data-v="%s">%s</td></tr>') % (
            esc(r['name'].lower()), r['slug'], esc(r['name']), inline(r['cat']), th, esc(r['group']), ('Latest signal %s %d' % (short(r['latest']), r['latest'].year)) if r['latest'] else '', r['score'], th, esc(r['group']), esc(r['group']),
            r['latest'].isoformat() if r['latest'] else '', ('%s %d' % (short(r['latest']), r['latest'].year)) if r['latest'] else '')
    arr = '<svg class="ic sm"><use href="#i-arrow"/></svg>'
    return ('<div class="view" data-view="home" data-default><p class="t52">Competitors</p>'
            '<p class="sys"><svg class="ic"><use href="#i-ok"/></svg>Last scan %s<span class="vr"></span>%d competitors followed</p>'
            '<p class="risk" style="margin-top:28px"><span data-th="High"><i class="dot h"></i><b>%d</b>High threat</span><span data-th="Moderate"><i class="dot m"></i><b>%d</b>Moderate threat</span><span data-th="Low"><i class="dot l"></i><b>%d</b>Low threat</span></p>'
            '<div class="sec" style="margin-top:40px"><div class="search"><svg class="ic"><use href="#i-search"/></svg><input type="search" placeholder="Search competitors" aria-label="Search competitors"></div>'
            '<table class="tb hub sticky"><thead><tr><th data-sort="asc">Competitor%s</th><th class="srt" data-sort="desc">Threat%s</th><th data-sort="asc">Group%s</th><th data-sort="desc">Latest signal%s</th></tr></thead><tbody>%s</tbody></table></div></div>') % (
            long(last), len(rows), n['High'], n['Moderate'], n['Low'], arr, arr, arr, arr, tr)


def build(folder, address=None, digest=None, stories=None):
    if digest: LINKS['digest'] = digest
    if stories: LINKS['stories'] = stories
    views, rows = [], []
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith('.md'):
            continue
        P = parse(os.path.join(folder, fn))
        key = fn[:-3]
        v, r = profile_view(P, None, key)
        views.append(v); rows.append(r)
    if not rows:
        raise ValueError('no profile files in %s' % folder)
    F = foot([BY])
    ver = VER
    h = hub(rows)
    h = h.replace('<div class="view" data-view="home" data-default>', '<div class="view" data-view="home" data-default data-version="%s">' % ver, 1)
    h = h[:-6] + F + '</div>'
    vs = ''.join(v.replace(' hidden>', ' data-version="%s" hidden>' % ver, 1)[:-6] + F + '</div>' for v in views)
    body = '<div class="page cq" data-address="%s">%s%s%s</div>' % (esc(address or '[page address]'), hdr('profiles'), h, vs)
    return kitfix(body)


def main(argv):
    pos, opts = [], {}
    i = 0
    while i < len(argv):
        if argv[i] in ('--address', '--digest-address', '--stories-address') and i + 1 < len(argv):
            opts[argv[i]] = argv[i + 1]; i += 2; continue
        pos.append(argv[i]); i += 1
    if len(pos) != 2 or not os.path.isdir(pos[0]):
        print('Usage: python3 scripts/render-profiles.py <profiles folder> <out.html> [--address URL] [--digest-address URL] [--stories-address URL]')
        return 2
    try:
        body = build(pos[0], opts.get('--address'), opts.get('--digest-address'), opts.get('--stories-address'))
        spec = importlib.util.spec_from_file_location('page_kit', os.path.join(ROOT, 'scripts', 'page-kit.py'))
        pk = importlib.util.module_from_spec(spec); spec.loader.exec_module(pk)
        page = pk.assemble(body, 'Competitors')
    except (OSError, ValueError, KeyError) as e:
        print('CANNOT BUILD: %s' % e)
        return 2
    with open(pos[1], 'w', encoding='utf-8') as f:
        f.write(page)
    print('WROTE %s: %d profiles' % (pos[1], body.count('data-version=') - 1))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
