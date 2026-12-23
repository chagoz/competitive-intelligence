import re, sys, argparse, html
p = argparse.ArgumentParser()
p.add_argument("mode", choices=["sheet", "payload", "parity", "record"])
p.add_argument("file")
p.add_argument("--topics", default="", help="topic names from the watch list, comma separated")
p.add_argument("--teams", default="", help="team names from the about-us file, comma separated")
p.add_argument("--whats-for-us", default="off", choices=["on", "off"], help="the What's for us line setting in configuration.md")
p.add_argument("--rendered", default="", help="parity mode: the edition as published on a read layer, markdown or HTML")
p.add_argument("--sections", default="", help="section headings the payload must contain, separated by |")
p.add_argument("--view", default="", help="parity mode, a page on a Claude Artifact: the view key to check, a competitor identifier or an edition's view key")
p.add_argument("--fields", default="", help="parity mode, profile on Notion: the page properties as returned, a JSON object")
p.add_argument("--scans-only", action="store_true", help="record mode, Step 5.1: check only the Scan lines, before the write plan has run")
p.add_argument("--list", default="", help="sheet and record modes: the competitor list; the check passes only once every listed competitor has its Scan line (Step 4, Step 5.1)")
p.add_argument("--record", default="", help="sheet mode: this run's run record; the sheet passes only once its write plan has run (Step 7, Step 10)")
a = p.parse_args()
t = open(a.file, encoding="utf-8-sig").read()
err = []
notes = []  # faults in the store itself, not between the store and its render: printed, never failing
def need(ok, msg):
    if not ok: err.append(msg)
for i, line in enumerate(t.splitlines(), 1):
    need(a.scans_only or chr(8212) not in line, f"em dash on line {i}")
teams = [x.strip() for x in a.teams.split(",") if x.strip()]
topics = [x.strip() for x in a.topics.split(",") if x.strip()]
def write_plan(rec):
    # The write plan runs at the end of the research pass (Step 7): every line has its result before the sheet shows.
    # A line tried again keeps its last result. The last Write plan ran line must match the results.
    rl = [l.rstrip() for l in rec.splitlines()]
    last = {}
    for l in rl:
        if re.match(r"^- Write plan line: ", l):
            key = re.sub(r"\s*Result:.*$", "", l)
            if re.search(r"Result: written\.?$", l):
                last[key] = "written"
            elif re.search(r"Result: failed, \S", l):
                last[key] = "failed"
            else:
                need(False, "write plan line without a result (written, or failed with its reason): " + l[19:80])
    done = {"written": 0, "failed": 0}
    for v in last.values():
        done[v] += 1
    ran = [m for m in (re.match(r"^- Write plan ran: (\d+) written, (\d+) failed\.?$", l) for l in rl) if m]
    need(ran, "the run record has no 'Write plan ran: [n] written, [m] failed.' line: run the write plan before the sheet")
    if ran:
        w, f = int(ran[-1].group(1)), int(ran[-1].group(2))
        need((w, f) == (done["written"], done["failed"]), f"write plan ran says {w} written, {f} failed, but the lines show {done['written']} written, {done['failed']} failed")
def clean(name):
    # A name as a reader writes it: a link as its text, no parenthetical, no bold, no final full stop.
    name = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", name)
    name = re.sub(r"\s*\([^)]*\)", "", name)
    return name.strip().strip("*").strip()
def forms(name):
    # The bullet whole, cut before a note, then cut at a comma: a name holding a comma still matches.
    c = clean(name)
    out = [c, re.split(r":| - | – ", c)[0], re.split(r":|,| - | – ", c)[0]]
    return [x.strip().rstrip(".").strip().lower() for x in out if x.strip()]
def listed(text):
    # The names under the group headings of the competitor list: 1 to 5, To sort, or an older Tier heading.
    names, under, entries = [], False, False
    def add(raw):
        f = forms(raw)
        if f and f[1] not in (n[1][1] for n in names):
            names.append((re.split(r":|,| - | – ", clean(raw))[0].strip(), f))
    for line in text.splitlines():
        h = re.match(r"^#{2,4} +(.*)$", line)
        if h:
            t = h.group(1).strip()
            under = bool(re.match(r"(?:[1-5] · |To sort\b|Tier \d\b)", t))
            # A group heading in another form would hide its names from the check: say so rather than pass.
            need(under or not re.match(r"(?:\d|Group\b|Tier\b)", t, re.I), f"the competitor list heading '{t[:40]}' is not read as a group: write it '### N · [group name]' so its competitors are checked")
            entries = False
            continue
        if not under:
            continue
        # A competitor written as a bold line of its own, with its details as bullets under it.
        b = re.match(r"^\*\*(.+?)\*\*(.*)$", line.strip())
        if b and not b.group(1).rstrip().endswith(":") and not b.group(2).startswith(":"):
            entries = True
            add(b.group(1))
            continue
        m = re.match(r"^[-*] +(.+?)\s*$", line)
        # A detail bullet ("- **Category:** ...") under a bold name is not a competitor.
        if m and not entries and not re.match(r"^\*\*[^*]+:\*\*|^\*\*[^*]+\*\*:", m.group(1)):
            add(m.group(1))
    return names
FILLER = re.compile(r"covered by|topic search|company searches|other names|as above|see above|same as|same search|included in|sweep|combined search|not scanned|not looked|skipped|not checked|topic pass|not opened", re.I)
# Found that says the company was not looked at at all.
NOT_DONE = re.compile(r"^(?:not scanned|not looked at|not checked|skipped|covered by|see above|same as above|included in)\b", re.I)
# A search engine is not a source of the company's own.
ENGINE = re.compile(r"\b(?:google|bing|duckduckgo|yahoo|search\.brave|ecosia)\.[a-z.]+", re.I)
# Looked at names a source of the company's own: an address such as name.com or name.com/news, or a search carrying it.
OWN = re.compile(r"\b[a-z0-9][a-z0-9-]*\.[a-z]{2,}\b", re.I)
EMPTY = re.compile(r"^(?:n/?a|none|tbd|todo|\?|-+|\.+|…)?$", re.I)
def own(looked, name):
    # An address other than a search engine's or, for a company with no website yet, a search for its name in quotes.
    if OWN.search(ENGINE.sub("", looked)):
        return True
    return any(name.lower() in q.lower() for q in re.findall(r'["\u201c]([^"\u201d]+)["\u201d]', looked))
def scans(rec, list_text):
    # Step 4: one Scan line per listed competitor, with what was looked at and what was found. A summary line never counts.
    have = {}
    for l in rec.splitlines():
        m = re.match(r"^- Scan: (.+?)\. Looked at: (.*?)\. Found: (.*?)\s*$", l.rstrip())
        if m:
            for f in forms(m.group(1)):
                have[f] = (m.group(2).strip(), m.group(3).strip().rstrip(".").strip())
    names = listed(list_text)
    need(names, "no listed competitor found under a group heading of the competitor list (### 1 · to ### 5 ·, ### To sort): the scan cannot be checked")
    seen = {}
    for n, f in names:
        got = next((have[x] for x in f if x in have), None)
        if got:
            seen.setdefault(got[0].lower(), []).append(n)
        if not got:
            need(False, f"no Scan line for {n}: scan it, then write '- Scan: {n}. Looked at: [its own sources or search]. Found: [what].' (Step 4)")
        elif EMPTY.match(got[0]) or EMPTY.match(got[1]):
            need(False, f"the Scan line for {n} needs what was looked at and what was found")
        elif got[1].lower().startswith("could not be read"):
            # Its sources could not be read: the line says so and the health line names it (Step 5.1, gap 3).
            # This line always passes, so a run is never left without a next move.
            pass
        elif FILLER.search(got[0]) or not own(got[0], n):
            w = FILLER.search(got[0])
            need(False, f"the Scan line for {n} names no source of its own ('{got[0][:60]}'{', because of the words ' + repr(w.group(0)) if w else ''}): look at {n} on its own, and name its website or the page opened, or with no website yet a search for \"{n}\" (Step 4)")
        elif NOT_DONE.match(got[1]):
            need(False, f"the Scan line for {n} says it was not looked at ('{got[1][:60]}'): look at {n} on its own, or write 'Found: could not be read: [the reason]' (Step 4)")
    for v, ns in seen.items():
        need(len(ns) <= 3, f"{len(ns)} Scan lines say they looked at the same thing ('{v[:60]}'): each competitor is looked at on its own sources (Step 4)")
    return len(names)
def scan_order(rec, n):
    # Step 6 scores only after the Step 5.1 scan check passed: its line comes before the write plan (Step 7).
    # A Scan check line counts when it covers today's list and comes before the last write plan: a search again
    # after a fix adds its own Scan check, then its own write plan, below the first ones.
    lines = rec.splitlines()
    ran = [k for k, l in enumerate(lines) if l.strip().startswith("- Write plan ran:")]
    start = ran[-2] + 1 if len(ran) > 1 else 0
    wp = next((k for k in range(start, len(lines)) if re.match(r"^- Write plan (?:line|ran):", lines[k].strip())), len(lines))
    done = [re.match(r"^- Scan check: PASS, (\d+) of (\d+) listed competitors\.$", l.strip()) for l in lines[:wp]]
    ok = any(m and int(m.group(1)) == n and int(m.group(2)) == n for m in done)
    need(ok, f"the run record needs '- Scan check: PASS, {n} of {n} listed competitors.' before its write plan lines: run the Step 5.1 scan check before scoring, copy its line into Progress, then rebuild from scoring (Step 6)")

if a.mode == "record":
    # Step 5.1 checks the scans before scoring, when the write plan has not run yet: --scans-only skips it.
    need(not a.scans_only or a.list, "--scans-only needs --list competitor-list.md")
    if not a.scans_only:
        write_plan(t)
    if a.list:
        n = scans(t, open(a.list, encoding="utf-8-sig").read())
        if a.scans_only:
            if not err:
                print(f"- Scan check: PASS, {n} of {n} listed competitors.")
        else:
            scan_order(t, n)
if a.mode == "sheet" and a.record:
    write_plan(open(a.record, encoding="utf-8-sig").read())
    if a.list:
        rec = open(a.record, encoding="utf-8-sig").read()
        scan_order(rec, scans(rec, open(a.list, encoding="utf-8-sig").read()))
if a.mode == "sheet":
    lines = [l for l in t.splitlines() if l.strip()]
    # Candidates are the lettered claims ("**A. claim**"); the thin-week answer options ("**A.** ...") are not.
    cands = re.split(r"^(?:\*\*)?[A-Z]\. ", t, flags=re.M)[1:]
    first = lines[0] if lines else ""
    if len(cands) >= 3:
        need(len(lines) > 1 and re.match(r"^\*\*🎯 Pick three signals to lead (digest #\d+|your first digest)\.\*\*$", first), "the sheet must open on its title: Pick three signals to lead digest #[N].")
    else:
        # A thin week (Step 9): one or two candidates are kept for a short edition, never picked as three.
        word = {1: "One signal", 2: "Two signals"}.get(len(cands), "")
        need(bool(word) and re.match(r"^\*\*🎯 " + word + r" for (digest #\d+|your first digest)\.\*\*$", first), f"a sheet with {len(cands)} candidate(s) opens on its thin-week title: {word or '[n] signals'} for digest #[N].")
        keep = re.search(r"(?m)^\*\*🎯 Keep (these (\d+)|this one) for (digest #\d+|your first digest)\?\*\*$", t)
        need(keep, "a thin-week sheet asks: Keep these [n] for digest #[N]? (Keep this one, with one candidate)")
        kept = (int(keep.group(2)) if keep.group(2) else 1) if keep else None
        need(not keep or kept == len(cands), f"the thin-week question keeps {kept} but the sheet shows {len(cands)} candidate(s)")
        need(not keep or (keep.group(2) is None) == (len(cands) == 1), "one candidate is asked as: Keep this one for digest #[N]?")
        # The keep options continue the letters after the candidates (M12): C and D with two, B and C with one.
        opts = re.findall(r"(?m)^- \*\*([A-Z])\.\*\* ", t)
        want = [chr(ord("A") + len(cands)), chr(ord("A") + len(cands) + 1)]
        need(opts == want, f"the thin-week options are lettered {' and '.join(want)}, after the candidates, not {' and '.join(opts) or 'none'}")
        need(not re.search(r"Which three|three letters|Pick three", t), "a thin-week sheet never asks for three")
    # No option carries a mark (M10), on a thin-week or a normal sheet: only option lines ("- **A.** ...") are read.
    # The mark is read as the message check reads it (scripts/check-messages.py, MARK and LOOSE_MARK): bracketed,
    # round or square, after an arrow, or after a comma, colon, dash, em dash or middle dot at the end; a star too.
    opt_lines = re.findall(r"(?m)^- \*\*[A-Z]\.\*\*.*$", t)
    mark_words = r"(?:suggested|recommended|suggest|recommend|default|best|preferred|your setting|our pick)"  # words an option never carries
    marked = re.compile(r"[(\[]\s*(?:suggested|recommended|your setting|default|best|preferred|our pick|my pick|top pick)\s*[)\]]"  # never on an option
                        r"|(?:\u2190|<-)\s*[*_]*\s*" + mark_words + r"\b"
                        r"|(?:[,;:]|\s[-\u2013]\s|\s*[\u2014\u00b7]\s*)\s*[*_]*\s*" + mark_words + r"\b(?=[\s*_.!)]*(?:$|\u00b7))"
                        r"|\u2b50", re.I)
    need(not any(marked.search(l) for l in opt_lines), "no option on a pick sheet carries a mark: options are never marked, silence says what happens")
    # One sentence (Step 9): the dates alone, or the dates then what the run lacks. The older two-sentence form,
    # "[dates]. Good run." or "Thin run: ...", is still read, for sheets written before.
    need(len(lines) > 1 and (re.match(r"^\d+ signals? found, [^.]+ to [^.]+\.$", lines[1].rstrip())
                             or re.match(r"^\d+ signals? found, [^.]+ to [^.,]+, (with gaps|fewer than usual): .+\.$", lines[1].rstrip())
                             or re.match(r"^\d+ signals? found, .+ to .+?\. (Good run\.|(Thin|Weak) run: [^.]+(\.[^.]+)*\.)$", lines[1].rstrip())),
         "the title needs one health line, one sentence: [n] signals found, [dates]. | [n] signals found, [dates], with gaps: ... | [n] signals found, [dates], fewer than usual: ...")
    # The sheet does one job, the pick: improvement blocks wait for the message after the result.
    for banned in ["How you can improve quality today", "What this run learned", "New on your radar", "We're building your memory", "Writing layer read", "Low quality run", "What do you want to do next"]:
        need(banned not in t, f"sheet carries '{banned}', which belongs after the result")
    # A search that stopped is resumed before any sheet is shown (Step 5.1): it is never a Thin reason.
    need(not (len(lines) > 1 and re.search(r"\bstop(ped|s)?\b", lines[1], re.I) and re.search(r"\b(search|pass|research)\b", lines[1], re.I)), "a stopped search is never named on the health line: it is resumed before the sheet (Step 5.1)")
    need(not (len(lines) > 1 and re.search(r"look[\s\u2010\u2011-]?backs?", re.sub(r"identity look[\s\u2010\u2011-]?back could not read", "", lines[1], flags=re.I), re.I)), "the health line names the identity look-back only as \"the identity look-back could not read [company]\": a due look-back runs before the pick (Step 5.1)")
    need(not re.search(r"^(Window|Read|Not read|Quality)[:,]", t, re.M), "the full readout waits for a request: the sheet shows the health line only")
    need(not re.search(r"Search incomplete", t), "an incomplete search shows no pick list")
    need(len(lines) > 1 and lines[-1].startswith("Details: "), "the sheet ends on a Details line")
    for n, c in enumerate(cands, 1):
        # A weaker candidate folds to one line only from the fourth on, on a sheet of three or more (Step 9):
        # the first three, and every candidate of a thin week, show in full.
        if n >= 4 and len(cands) >= 3 and re.search(r"\b(Weaker|Folded):", c.split("\n", 1)[0]):
            continue
        for f in ["Event date:", "Score:", "Source:"]:
            need(f in c, f"candidate {n}: field '{f}' missing")
        need(re.search(r"Source:(\*\*)? \[(Self-declared|Independent, verified)\].*https?://", c), f"candidate {n}: source needs origin tag and URL")
if a.mode == "payload":
    # The source file is plain Markdown: a Markdown preview shows an HTML tag as text.
    body = re.sub(r"(?s)```.*?```", "", t)
    for i, line in enumerate(body.splitlines(), 1):
        m = re.search(r"</?(?:i|b|em|strong|br|code|span|p|div|u|mark|font)\b[^>]*>", line, re.I)
        need(not m, f"HTML tag {m.group(0) if m else ''} in the source file: write it in Markdown")
    for h in [x.strip() for x in a.sections.split("|") if x.strip()]:
        need(h in t, f"section missing: {h}")
    # Stored forms (digest-template-structure.md, Stored forms): each part in one form, so a page shows it as it is.
    lines = [l.rstrip() for l in body.splitlines()]
    EMOJI = re.compile("[\\u2600-\\u27bf\\U0001f000-\\U0001faff\\u2b00-\\u2bff]")
    GAPS = ["Not scanned", "Stopped early", "Could not be read", "Not confirmed", "Missing"]
    ROW = re.compile(r"^\*[^*·]+ · (Quiet|Unconfirmed) · [^*]{3,}\*\\?$")
    KIND = re.compile(r"^\*(Sales point|Content angle|Product signal)\*\\$")
    def section(name):
        out, on = [], False
        for l in lines:
            if re.match(r"^#{1,2} ", l):
                on = name.lower() in l.lower()
                continue
            if on:
                out.append(l)
        return out
    def grey(l):
        return re.fullmatch(r"\*[^*].*[^*]\*\\?|\*[^*]\*\\?", l.strip()) is not None
    # The page title: the digest's number or the flash report's question, never a date.
    h1 = next((l.strip() for l in lines if l.startswith("# ") and re.search(r"Digest\b|Flash Report", l)), "")
    if h1:
        DATE = r"(\d{1,2} \w+ \d{4}|\w+ \d{1,2}, \d{4}|\d{4}-\d{2}-\d{2})"
        need(re.fullmatch(r"# Competitive Intelligence Digest #\d+", h1) or (h1.startswith("# Flash Report: ") and not re.search(r",?\s*" + DATE + r"\s*$", h1)), f"the page title is 'Competitive Intelligence Digest #[N]' or 'Flash Report: [the question]', with no date: {h1}")
        sub = next((l for l in lines[lines.index(h1) + 1:] if l.strip() and l.strip() != "---"), "")
        need(not EMOJI.search(sub), "the opening subtitle carries an emoji")
    need(not re.search(r"So what for us", body), "the callout is named What's for us, never So what for us")
    # Item titles: bold, alone on their line, ending in a hard line break; no number, no final full stop.
    for name in ["things to remember", "This week in AI", "Regulation watch", "Opportunities", "ways to play"]:
        for l in section(name):
            s0 = l.strip()
            need(not re.match(r"^\d+[.)]\s+\*\*[^*]+\*\*\\?$", s0), f"{name}: an item title carries a number: {s0[:50]}")
            m = re.match(r"^\*\*(.+?)\*\*", s0)
            if m:
                tt = EMOJI.sub("", m.group(1)).strip()
                need(not re.match(r"^\d+[.)]\s", tt), f"{name}: an item title carries a number: {tt[:50]}")
                need(not tt.endswith("."), f"{name}: an item title ends with a full stop: {tt[:50]}")
                need(re.fullmatch(r"\*\*(?:[^*]|\*[^*]+\*)+\*\*\\", s0) or re.match(r"^\d+[.)]\s", s0), f"{name}: an item title stands alone on its line and ends with a backslash: {s0[:50]}")
    # The lead section is titled by its count (Step 9, a thin week): One thing, Two things or Three things to remember.
    other = next((l for l in lines if re.match(r"^#{1,2} .*\bto remember\b", l) and not re.search(r"\b(One thing|Two things|Three things) to remember", l)), "")
    need(not other, f"the lead section is titled One thing, Two things or Three things to remember, not: {other.lstrip('# ').strip()}")
    lead = next((l for l in lines if re.match(r"^#{1,2} .*\b(One thing|Two things|Three things) to remember", l)), "")
    if lead:
        count = {"one thing": 1, "two things": 2, "three things": 3}[re.search(r"(One thing|Two things|Three things)", lead).group(1).lower()]
        got = sum(1 for l in section("to remember") if re.match(r"^\*\*", l.strip()))
        need(got == count, f"'{lead.lstrip('# ').strip()}' holds {got} item(s): the title's count and the items must match")
    # What's for us callout, under the lead items: always under a High 4 or 5 lead (analysis-rules.md §3), one OKR line at most.
    items, cur = [], None
    for l in section("to remember"):
        if re.match(r"^\*\*", l.strip()):
            cur = [l]
            items.append(cur)
        elif cur is not None:
            cur.append(l)
    for it in items:
        txt = "\n".join(it)
        if re.search(r"🔴 High [45]/5", txt):
            need(re.search(r"(?m)^> \*\*What's for us\.\*\* ", txt), f"a High 4 or 5 lead carries a What's for us callout: {it[0].strip()[:50]}")
    block = []
    for l in section("to remember") + [""]:
        if l.startswith(">"):
            block.append(l)
            continue
        if block:
            need(block[0].startswith("> **What's for us.** "), f"a callout opens with > **What's for us.** : {block[0][:50]}")
            for q in block[1:]:
                need(q.startswith("> OKR: "), f"a callout's second line is > OKR: [the OKR]: {q[:50]}")
            need(len(block) <= 2, "a callout holds its text and one OKR line at most")
            need(all(q.endswith("\\") for q in block[:-1]), "every callout line but the last ends with a backslash")
        block = []
    # Follow-up tracker: one line per row, Open or Closed first, Open rows first.
    seen_closed = False
    for l in section("Follow-up tracker"):
        s0 = l.strip()
        if s0 and s0 != "---" and not grey(s0):
            m = re.match(r"^\*\*(Open|Closed)\*\* · ", s0)
            need(m, f"Follow-up tracker: a row opens with Open or Closed: {s0[:50]}")
            if m:
                need(not re.match(r"^\*\*(Open|Closed)\*\* · [^.]*?\b(Still open|Escalating|Resolved)\b", s0), f"Follow-up tracker: readers see only Open or Closed: {s0[:50]}")
                need(not (m.group(1) == "Open" and seen_closed), "Follow-up tracker: Open rows come before Closed rows")
                seen_closed = seen_closed or m.group(1) == "Closed"
        need(not re.match(r"^\W*(Still open|Escalating|Resolved)\b", s0.lstrip("*|> ")), f"Follow-up tracker: readers see only Open or Closed: {s0[:50]}")
    # Competitor pulse: quiet and unconfirmed competitors are rows under Other competitors, never entries.
    pulse = section("Competitor pulse")
    lab = [i for i, l in enumerate(pulse) if re.fullmatch(r"\*\*Other competitors\*\*", l.strip())]
    for i, l in enumerate(pulse):
        s0 = l.strip()
        if re.search(r"· (Quiet|Unconfirmed) ·", s0) or re.search(r"No significant update", s0):
            need(lab and i > lab[0], f"Competitor pulse: a quiet or unconfirmed competitor is a row under Other competitors: {s0[:50]}")
    entries = re.split(r"(?m)^### ", "\n".join(pulse[:lab[0]] if lab else pulse))[1:]
    for e in entries:
        content = [x.strip() for x in e.split("\n")[1:] if x.strip() and x.strip() != "---"]
        if content and all(grey(x) for x in content):
            need(content == ["*Nothing else this week.*"], f"Competitor pulse: an entry with no news is a row under Other competitors: {e.split(chr(10))[0][:40]}")
    if lab:
        after = [l.strip() for l in pulse[lab[0] + 1:] if l.strip() and l.strip() != "---"]
        need(after, "Competitor pulse: Other competitors has no row")
        for s0 in after:
            need(ROW.match(s0), f"Competitor pulse: an Other competitors row reads *[Name] · Quiet or Unconfirmed · [note]*: {s0[:50]}")
        need(all(x.endswith("\\") for x in after[:-1]), "Competitor pulse: every Other competitors row but the last ends with a backslash")
        st = [m.group(1) for m in (ROW.match(x) for x in after) if m]
        need(st == sorted(st, key=lambda w: w != "Quiet"), "Competitor pulse: Quiet rows come before Unconfirmed rows")
        # Unconfirmed competitors that share a reason are one row naming them; a Quiet row names one competitor.
        nts = {}
        for s0 in after:
            m = re.match(r"^\*([^*·]+) · (Quiet|Unconfirmed) · ([^*]+)\*\\?$", s0)
            if not m:
                continue
            need(m.group(2) == "Unconfirmed" or ", " not in m.group(1), f"Competitor pulse: a Quiet row names one competitor, with its own last signal: {s0[:50]}")
            if m.group(2) == "Unconfirmed":
                k = " ".join(re.sub(r"[^\w\s]", " ", m.group(3).lower()).split())
                need(k not in nts, f"Competitor pulse: Unconfirmed competitors that share a reason are one row naming them all, '*{nts.get(k, '?')}, {m.group(1).strip()} · Unconfirmed · <note>*': {s0[:50]}")
                nts[k] = m.group(1).strip()
    # Gap lines open with one of five words. Closing lines and open questions are findings, not gaps.
    last_h2 = max([i for i, l in enumerate(lines) if l.startswith("## ")] or [0])
    closing = next((i for i in range(last_h2, len(lines)) if lines[i].strip() == "---"), len(lines))
    skip = set(range(closing, len(lines)))
    # The closing lines are the last grey lines of the page, before the date line, divider or not.
    tail = [i for i, l in enumerate(lines) if l.strip()]
    k = len(tail) - 2
    while k >= 0 and grey(lines[tail[k]].strip()) and not lines[tail[k]].lstrip().startswith("🌟"):
        skip.add(tail[k])
        k -= 1
    on = False
    for i, l in enumerate(lines):
        if l.startswith("## "):
            on = "open questions" in l.lower()
        if on:
            skip.add(i)
    for i, l in enumerate(lines):
        s0 = l.strip()
        if grey(s0) and not ROW.match(s0):
            inner = s0.rstrip("\\").strip("*").strip()
            opens = [g for g in GAPS if inner.startswith(g + ":") or re.match(re.escape(g) + r", [^:]+: \S", inner)]
            starts = [g for g in GAPS if re.match(re.escape(g) + r"\b", inner)]
            need(i in skip or not starts or opens, f"a gap line opens with one of {', '.join(GAPS)} and a colon: {inner[:60]}")
            # "Missing" alone is an ordinary word mid-sentence; the other four name a gap wherever they sit.
            mid = [g for g in GAPS[:4] if g.lower() in inner.lower()]
            need(i in skip or not mid or opens, f"a gap line opens with one of {', '.join(GAPS)} and a colon: {inner[:60]}")
    # Gaps that share their opening word and reason inside one block (up to the next heading or bold label) are one
    # line (digest-template-structure.md, Gap line).
    seen, norm = {}, lambda x: " ".join(re.sub(r"[^\w\s]", " ", x.lower()).split())
    for i, l in enumerate(lines):
        s0 = l.strip()
        if s0.startswith("#") or re.fullmatch(r"\*\*[^*]+\*\*\\?", s0):
            seen = {}
            continue
        if not grey(s0) or ROW.match(s0):
            continue
        inner = s0.rstrip("\\").strip("*").strip()
        g = next((g for g in GAPS if inner.startswith(g + ":") or inner.startswith(g + ", ")), None)
        if not g:
            continue
        rest = inner[len(g):]
        m = re.match(r", ([^:]+): ", rest)
        why = m.group(1) if m else (rest[1:].split(", ", 1)[1] if ", " in rest[1:] else "")
        if why:
            key = (g, norm(why))
            need(key not in seen, f"two gap lines in one block share their opening word and reason; write them once, '{g}, {why.rstrip('.')}: <A>, <B>.': {inner[:60]}")
            seen[key] = i
    # Theme Watch: a theme the run could not read is a gap line under the table, never a row.
    for m in re.finditer(r"(?m)^\|\s*\**Theme[^\n]*\n\|[\s|:-]+\n((?:\|[^\n]*\n?)*)", t):
        for r_ in m.group(1).splitlines():
            c = [x.strip() for x in r_.strip().strip("|").split("|")]
            need(not any(re.match(r"\W*(?:" + "|".join(GAPS) + r")\b", re.sub(r"[*_`]", "", x)) for x in c[1:]), f"Theme Watch: an unread theme is a gap line under the table, not a row: {c[0][:40]}")
    # Opportunities: the kind on its own line, then the title.
    opp = section("Opportunities")
    titles = 0
    for i, l in enumerate(opp):
        s0 = l.strip()
        if s0.startswith("**"):
            titles += 1
            above = next((x.strip() for x in reversed(opp[:i]) if x.strip()), "")
            need(KIND.match(above), f"Opportunities: the kind (Sales point, Content angle or Product signal) sits on its own line before the title, ending with a backslash: {s0[:50]}")
    need(titles == sum(1 for l in opp if KIND.match(l.strip())), "Opportunities: one kind line per opportunity")
    # Next week watch list: a bold title on its own line, then what to watch under it.
    wl, after_title = [], False
    for l in section("Next week watch list"):
        s0 = l.strip()
        if grey(s0) or s0.startswith("🌟"):
            break
        wl.append(s0)
    for s0 in wl:
        if not s0 or s0 == "---":
            continue
        if re.fullmatch(r"\*\*[^*]+[^*:]\*\*\\", s0):
            need(not after_title, "Next week watch list: what to watch is missing under a title")
            after_title = True
        else:
            need(after_title and not s0.startswith("**"), f"Next week watch list: a row is a bold title alone on its line ending with a backslash, then what to watch: {s0[:50]}")
            after_title = False
    need(not after_title, "Next week watch list: what to watch is missing under the last title")
if a.mode == "parity":
    def plain(x):
        x = re.sub(r'(<[^>]*?(?<![\w-])icon="([^"]*)"[^>]*>)(\s*)(?!\s*(?:<[^>]+>\s*)*\2)', lambda m: m.group(1) + m.group(3) + m.group(2) + " ", x)
        if re.search(r"<(h[1-6]|p|div|section|table|span|callout|details|aside)\b", x, re.I):
            x = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", x)
            x = re.sub(r"(?i)<h([1-6])[^>]*>", lambda m: "\n" + "#" * int(m.group(1)) + " ", x)
            x = re.sub(r"(?i)<t[dh]\b[^>]*>", "| ", re.sub(r"(?i)</t[dh]>", " ", re.sub(r"(?i)</tr>", "|\n", x)))
            x = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h[1-6]|summary|details|blockquote|aside)>", "\n", x)
            x = html.unescape(re.sub(r"<[^>]+>", "", x))
        return x
    if not a.rendered:
        print("FAIL\n- parity mode needs --rendered"); sys.exit(1)
    raw = open(a.rendered, encoding="utf-8").read()
    view_page = raw
    if a.view:
        # A Claude page holds every edition, or every profile, as a view: keep only this one.
        # The view is the element carrying data-view="KEY" (an older page: <section id="v-KEY">), read to its own closing tag.
        body = None
        mv = re.search(r'(?is)<(div|section)\b[^>]*\bdata-view="' + re.escape(a.view) + r'"[^>]*>', raw) or re.search(r'(?is)<(section)\b[^>]*\bid="v-' + re.escape(a.view) + r'"[^>]*>', raw)
        if mv:
            depth, tag = 1, mv.group(1).lower()
            for m in re.finditer(r"(?i)<(/?)" + tag + r"\b[^>]*>", raw[mv.end():]):
                depth += -1 if m.group(1) else 1
                if not depth:
                    body = raw[mv.end():mv.end() + m.start()]
                    break
        need(body is not None, f"no view for {a.view} on the rendered page")
        raw = "<html><body>" + (body or "") + "</body></html>"
    view_page = raw
    # A Claude page drawn by the page kit (docs/design-system.md) shows the stored content in its components:
    # a section title is an eyebrow, a competitor heading is a linked item title, Talk or Implement and the threat
    # are a meta line ("High threat 4"), a Follow-up row is a status word, an Other competitors row is a table row.
    # Each is read back into the stored form before comparing, so a dropped or changed part still fails.
    kit = bool(re.search(r'<section\b[^>]*class="sec"', raw)) and ('class="eyebrow"' in raw or 'class="t52"' in raw)
    if kit and a.view and mv:
        # Every word a reader can see on the view is read (docs/design-system.md, section 3, R6): the parts the
        # comparison below does not read as stored text are checked here against the stored edition, the run's date
        # or the kit's one wording. Hidden or commented text, words in a tooltip, the title, date line and covers
        # line, the key, the side rail and every Read date.
        import datetime
        from html.parser import HTMLParser
        MON = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
        DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        # The kit's one wording for each word a tooltip explains, and for the key (docs/design-system.md, section 3, R6).
        DEFS = {"Confirmed": "Confirmed: we are confident this is accurate, whoever said it.",
                "Reported": "Reported: credible, but not fully verified yet.",
                "Inferred": "Inferred: our own reading, not stated by a source.",
                "Our reading": "What we conclude from the evidence, not what they say."}
        KEY = ["Implement: they shipped it", "Talk: they said it"]
        CHROME = {"Download PDF", "Copy link", "Send by email", "Post to Slack", "Copy the page text"}
        DM = r"\d{1,2}(?: and \d{1,2})? (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?: \d{4})?"
        # A source's own date, as its tooltip shows it: one note on when the source is dated, nothing else.
        SNOTE = re.compile(r"(?:(?:Dated|Seen|Checked|Edited|Modified|Published|Updated|Newest item) " + DM + r"(?:, year not shown)?|Undated(?:, read " + DM + r")?)\.?")

        class N:
            def __init__(s, tag, at, up):
                s.tag, s.at, s.up, s.kids = tag, at, up, []
            def cls(s):
                return (s.at.get("class") or "").split()
            def has(s, c):
                return c in s.cls()
            def iter(s):
                yield s
                for k in s.kids:
                    if isinstance(k, N):
                        yield from k.iter()
            def text(s):
                return " ".join("".join(k if isinstance(k, str) else " " + k.text() + " " for k in s.kids).split())
            def ups(s):
                x = s.up
                while x is not None:
                    yield x
                    x = x.up
            def first(s, f):
                return next((x for x in s.iter() if x is not s and f(x)), None)

        class B(HTMLParser):
            VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "use"}
            def __init__(s):
                super().__init__(convert_charrefs=True)
                s.root = s.cur = N("#root", {}, None)
                s.notes = []
            def handle_starttag(s, tag, at):
                n = N(tag, {k: (v if v is not None else "") for k, v in reversed(at)}, s.cur)
                n.dup = len({k for k, v in at}) < len(at)
                s.cur.kids.append(n)
                if tag not in s.VOID:
                    s.cur = n
            def handle_startendtag(s, tag, at):
                s.cur.kids.append(N(tag, {k: (v if v is not None else "") for k, v in at}, s.cur))
            def handle_endtag(s, tag):
                x = s.cur
                while x is not None and x.tag != tag:
                    x = x.up
                if x is not None and x.up is not None:
                    s.cur = x.up
            def handle_data(s, d):
                if s.cur.tag not in ("script", "style"):
                    s.cur.kids.append(d)
            def handle_comment(s, d):
                s.notes.append(d)

        vb = B()
        vb.feed(raw)
        vb.close()
        V = vb.root
        vat = dict(re.findall(r'([\w-]+)="([^"]*)"', mv.group(0)))
        isp = t.startswith("---\n")
        wtoks = lambda x: re.findall(r"[a-z0-9]+", html.unescape(x).lower().replace("’", "'"))
        def dmy(x):
            # Day and month of each date written "24 Nov", "24 November 2026", "2026-11-24"; the year when given.
            out = []
            for m in re.finditer(r"\b(\d{4})-(\d{2})-(\d{2})\b|\b(\d{1,2})(?: and (\d{1,2}))? (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?: (\d{4}))?\b|\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (\d{1,2}),? (\d{4})\b", x):
                if m.group(1):
                    got = [(int(m.group(3)), int(m.group(2)), int(m.group(1)))]
                elif m.group(6):
                    mo = MON.index(m.group(6).lower()) + 1
                    yr = int(m.group(7)) if m.group(7) else None
                    got = [(int(m.group(4)), mo, yr)] + ([(int(m.group(5)), mo, yr)] if m.group(5) else [])
                else:
                    got = [(int(m.group(9)), MON.index(m.group(8).lower()) + 1, int(m.group(10)))]
                for d in got:
                    # A day that no month holds (31 Nov, 2026-13-01) is not a date: it is left for the words check.
                    if real(d):
                        out.append(d)
            return out
        def real(d, yr=2000):
            try:
                datetime.date(d[2] or yr, d[1], d[0])
                return True
            except ValueError:
                return d[:2] == (29, 2) and d[2] is None
        def before(d):
            # The day before d, with no year when d has none.
            try:
                b_ = datetime.date(d[2] or 2001, d[1], d[0]) - datetime.timedelta(days=1)
            except ValueError:
                return d
            return (b_.day, b_.month, b_.year if d[2] else None)
        same = lambda d, e: d[:2] == e[:2] and (d[2] is None or e[2] is None or d[2] == e[2])
        pub = None
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", vat.get("data-published", "")):
            y_, m_, d_ = map(int, vat["data-published"].split("-"))
            try:
                pub = datetime.date(y_, m_, d_)
            except ValueError:
                pub = None
        need(isp or pub is not None, "the view carries no data-published date (or not a real day), so its date line and Read dates cannot be checked")
        pubd = (pub.day, pub.month, pub.year) if pub else None
        body_src = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
        sec_of = lambda n: next((x for x in n.ups() if x.tag == "section"), None)
        stories = lambda n: any(x.tag == "section" and x.at.get("id", "").endswith("--stories") for x in n.ups())

        # Hidden or commented: a reader never sees it, so it must not hold words (C3). The view's own hidden is
        # the page script's, opened when the view is shown.
        for c in vb.notes:
            need(not re.search(r"\w", c), "text in an HTML comment, which a reader never sees: " + " ".join(re.sub(r"<[^>]+>", " ", c).split())[:60])
        for n in V.iter():
            if n is V:
                continue
            gone = "hidden" in n.at or n.tag in ("template", "noscript") or re.search(r"display\s*:\s*none|visibility\s*:\s*hidden", n.at.get("style", ""), re.I)
            if gone and n.text():
                need(False, "text a reader never sees (hidden or display:none): " + n.text()[:60])
            elif n.text():
                # The kit styles a page from its own classes: an inline style may only set spacing or the link line,
                # since any other (opacity, size, colour, position, clipping) can hide words from a reader.
                odd = [d_.split(":")[0].strip().lower() for d_ in n.at.get("style", "").split(";") if d_.strip()]
                odd = [d_ for d_ in odd if not re.fullmatch(r"text-decoration|margin(?:-\w+)?|padding(?:-\w+)?", d_)]
                # A negative margin can push words off the page.
                odd += ["a negative %s" % d_.split(":")[0].strip() for d_ in n.at.get("style", "").split(";") if re.match(r"\s*margin", d_, re.I) and "-" in d_.split(":", 1)[-1]]
                need(not odd, "a style the page kit does not give (%s), which can hide words from a reader: %s" % (", ".join(odd), n.text()[:60]))
            if n.at.get("title", "").strip():
                need(False, "a browser tooltip (title) the page check cannot compare: " + n.at["title"][:60])
            if n.has("vr") and n.text():
                need(False, "words inside a divider, which the page kit hides: " + n.text()[:60])
            if n.tag == "span" and n.text() and any(x.has("when") for x in n.ups()) and any(x.has("er") for x in n.ups()):
                need(False, "words in a part the page kit hides (.er .when span): " + n.text()[:60])
            if n.tag in ("style", "script", "link", "iframe", "object", "embed"):
                need(False, "a <%s> inside the view, which can change or hide what a reader sees; the page kit keeps them outside every view" % n.tag)
            if n.at.get("alt", "").strip():
                need(False, "words in an image's alt text, which the page check cannot compare: " + n.at["alt"][:60])
            if n.tag == "svg" and n.text():
                need(False, "words inside a drawing (svg), which the page check cannot compare: " + n.text()[:60])
            if n.tag in ("aside", "footer") and sec_of(n) is not None and n.text():
                need(False, "an %s inside a section holds words the page check cannot compare: %s" % (n.tag, n.text()[:60]))

        # The words of the stored source lines (an edition's [Origin] lines, a profile point's Sources and Dated).
        NOTEW = {"dated", "undated", "read", "year", "not", "shown", "and", "to"}
        slines = [l for l in t.splitlines() if re.search(r"\[(?:Self-declared|Independent)|^- (?:Sources|Dated):|✅|🟠|◽", l.strip())]
        def seg(name):
            # The stored words that go with one source: on an edition, its line from its name to the next origin;
            # on a profile, the Sources and Dated lines of the point that names it.
            nt, out, dts = wtoks(name), set(), []
            if not nt:
                return out, dts
            if isp:
                for blk in re.split(r"(?m)^(?=#{3,4} )", body_src):
                    sl_ = re.search(r"(?m)^- Sources: (.*)$", blk)
                    if sl_ and " ".join(nt) in " ".join(wtoks(re.sub(r"\]\([^)]*\)", "]", sl_.group(1)))):
                        both = " ".join(re.findall(r"(?m)^- (?:Sources|Dated): (.*)$", blk))
                        out |= set(wtoks(both))
                        dts += dmy(re.sub(r"\]\([^)]*\)", "]", both))
                return out, dts
            for l in slines:
                lt_ = wtoks(re.sub(r"\]\([^)]*\)", "]", l))
                for i in range(len(lt_) - len(nt) + 1):
                    if lt_[i:i + len(nt)] == nt:
                        j = i + len(nt)
                        while j < len(lt_) and lt_[j] not in ("self", "independent"):
                            j += 1
                        out |= set(lt_[i:j])
                        dts += dmy(" ".join(lt_[i:j]).title().replace(" And ", " and "))
            return out, dts
        # Tooltips (C1): a word tooltip holds the kit's one definition of its word; a source tooltip holds only the
        # source's own date note (its date is compared with the stored source line below); a story tooltip's names
        # are compared with the stored line (Stories that built). Any other tooltip fails: the check cannot read it.
        for n in V.iter():
            if not n.has("pop") or stories(n):
                continue
            tip = next((x for x in n.ups() if x.has("tip")), None)
            word = ""
            if tip is not None:
                u = next((k for k in tip.kids if isinstance(k, N) and k.tag in ("u", "a")), None)
                word = u.text() if u is not None else ""
            tx = n.text()
            if word in DEFS:
                need(tx == DEFS[word], "the %s tooltip says '%s', not the page kit's words: %s" % (word, tx[:60], DEFS[word]))
            elif any(x.tag == "table" and x.has("sty") for x in n.ups()):
                okl = all(k.has("li2") and k.text() == " ".join(b_.text() for b_ in k.iter() if b_.tag == "b") for k in n.kids if isinstance(k, N))
                need(okl and not "".join(k for k in n.kids if isinstance(k, str)).strip(), "a story tooltip holds more than the competitors' names: " + tx[:60])
            elif any(x.has("src") for x in n.ups()):
                # A dating note the run stored with the source ("about 8 October 2026", "from its upload path") may
                # stand after the note's first word: every other word must be in the stored source lines.
                lead = re.match(r"(?:Dated|Seen|Checked|Edited|Modified|Published|Updated|Newest item|Undated)\b", tx)
                own, odts = seg(word)
                # One note, and every date in it is a date its own stored source line gives.
                need(not re.search(r"[.!?]\s+\S", tx), "a source tooltip holds more than one note: " + tx[:60])
                need(all(any(same(d, e) for e in odts) for d in dmy(tx)), "a source tooltip names a date its stored source line does not: " + tx[:60])
                more = [w for w in wtoks(re.sub(DM, " ", tx)) if w not in own and w not in NOTEW]
                lw = lead.group(0).lower().split()[0] if lead else ""
                # The note's first word follows the stored line: Seen, Checked, Edited... only when the stored source says so.
                need(bool(lead) and not more and (lw in ("dated", "undated") or lw in own),
                     "a source tooltip says '%s', but its stored source line does not: %s" % (tx[:60], " ".join(more) or lw))
            elif tx in CHROME or all(p_ in CHROME for p_ in re.split(r"\s{2,}|(?<=[a-z])\s(?=(?:Send|Post|Copy) )", tx)):
                pass
            else:
                need(False, "a tooltip the page check cannot compare with the stored edition: " + tx[:60])

        # The stored opening: the title, then everything up to the first section.
        h1s = list(re.finditer(r"(?m)^# (.+)$", body_src))
        h1k = [m for m in h1s if re.search(r"Digest|Flash Report|Monthly|Reality check", m.group(1))] or h1s
        sh1 = h1k[-1] if h1k else None
        opening = body_src[sh1.end():].split("\n## ", 1)[0] if sh1 else ""
        main_ = V.first(lambda x: x.has("main")) or V
        ti = main_.first(lambda x: x.has("t52"))
        need(ti is not None, "the view has no title (t52)")
        if ti is not None:
            if isp:
                nm = re.search(r'(?mi)^"?name"?:\s*"?(.*?)"?\s*$', t.split("\n---\n", 1)[0])
                want = nm.group(1) if nm else ""
            else:
                want = re.sub(r"[*_`]", "", sh1.group(1)).strip() if sh1 else ""
            need(ti.text() == want, "the title reads '%s', but the stored title is '%s'" % (ti.text()[:60], want[:60]))
            # The date line (C2), just above the title on an edition: the run's date.
            sib = [k for k in ti.up.kids if isinstance(k, N)]
            prev = sib[sib.index(ti) - 1] if sib.index(ti) > 0 else None
            if not isp and pub is not None:
                dl = prev.text() if prev is not None and prev.has("eyebrow") else ""
                m = re.fullmatch(r"(?:(\w+day) )?(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?: (\d{4}))?(?: W(\d{1,2}))?", dl)
                ok = bool(m) and int(m.group(2)) == pub.day and MON.index(m.group(3).lower()) + 1 == pub.month \
                    and (not m.group(1) or m.group(1) == DAYS[pub.weekday()]) and (not m.group(4) or int(m.group(4)) == pub.year) \
                    and (not m.group(5) or int(m.group(5)) == pub.isocalendar()[1])
                need(ok, "the date line reads '%s', not the run's date %s %d %s, week %d" % (dl[:40], DAYS[pub.weekday()], pub.day, MON[pub.month - 1].capitalize(), pub.isocalendar()[1]))
        # The covers line (C2): the window the stored opening states. Beside it, a blind spot names the day the
        # window ends (after) or the day after it, or the run's date; any other note holds only the opening's words
        # and dates. Nothing else may sit in the line.
        if not isp:
            sysl = main_.first(lambda x: x.has("sys"))
            MN = r"(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)"
            cov = re.search(r"(?:Covering|Covers) (\d{1,2})(?: " + MN + r")?(?: (\d{4}))? to (\d{1,2}) " + MN + r"(?: (\d{4}))?", opening)
            sd = []
            if cov:
                y2 = int(cov.group(6)) if cov.group(6) else None
                sd = [(int(cov.group(1)), MON.index((cov.group(2) or cov.group(5))[:3].lower()) + 1, int(cov.group(3)) if cov.group(3) else y2),
                      (int(cov.group(4)), MON.index(cov.group(5)[:3].lower()) + 1, y2)]
            odates = dmy(opening)
            otoks = set(wtoks(re.sub(r"\b(\w{3})[a-z]*\b", r"\1 \g<0>", opening))) | {"covers", "to"}
            if sysl is not None:
                loose_ = "".join(k for k in sysl.kids if isinstance(k, str)).strip()
                need(not loose_, "the line under the title holds words outside its parts: " + loose_[:60])
                for k in sysl.kids:
                    if isinstance(k, N) and k.text() and not k.has("u"):
                        need(False, "the line under the title holds a part the page kit does not draw: " + k.text()[:60])
            us_ = [k for k in sysl.kids if isinstance(k, N) and k.has("u")] if sysl is not None else []
            need(not cov or sum(1 for u in us_ if u.text().startswith("Covers ")) == 1, "the line under the title must show the stored window once, as 'Covers <start> to <end>'")
            for u in us_:
                x = u.text()
                if x.startswith("Covers "):
                    pd = dmy(re.sub(r"^Covers (\d{1,2}) to", lambda m_: "Covers %s %s to" % (m_.group(1), (cov.group(5) if cov else "")), x))
                    need(re.fullmatch(r"Covers " + DM + " to " + DM, x) is not None and len(pd) == 2 and len(sd) == 2 and all(same(p_, s_) for p_, s_ in zip(pd, sd)), "the covers line reads '%s', but the stored edition covers %s" % (x[:40], cov.group(0) if cov else "no window"))
                elif x.startswith("Blind spot"):
                    ds = dmy(x)
                    ok_ = len(ds) == 1 and re.fullmatch(r"Blind spot (?:after )?" + DM, x) is not None and len(sd) == 2
                    if ok_:
                        end_ = sd[1]
                        ok_ = same(ds[0], end_) if x.startswith("Blind spot after") else (same(before(ds[0]), end_) or (pubd is not None and same(ds[0], pubd)))
                    need(ok_, "the blind spot reads '%s', but the stored window ends %s" % (x[:40], "%d %s" % (sd[1][0], MON[sd[1][1] - 1].capitalize()) if sd else "nowhere"))
                else:
                    ds = dmy(x)
                    need(all(any(same(d, e) for e in odates) for d in ds), "the line under the title names a date the stored opening does not: " + x[:60])
                    rest = [w for w in wtoks(re.sub(DM, " ", x)) if w not in otoks]
                    need(not rest, "the line under the title holds words the stored opening does not: %s (%s)" % (x[:60], " ".join(rest)))

        # The key (C2): the kit's one wording, in this order.
        for k in V.iter():
            if k.has("key"):
                got = [s_.text() for s_ in k.kids if isinstance(s_, N)]
                need(got == KEY and not "".join(s_ for s_ in k.kids if isinstance(s_, str)).strip(), "the key reads '%s', not the page kit's: %s" % (" | ".join(got)[:80], " | ".join(KEY)))
        # The side rail (C2): a pick names its item's title; every other link names its section as the section's
        # title does (a long title may be cut to its first words, or, when long, named by its first word and words
        # the section holds); every link opens a part of the view, once. Nothing else in the rail holds words but
        # its own title and the key.
        ids = {x.at["id"]: x for x in V.iter() if x.at.get("id")}
        for rl in [x for x in V.iter() if x.has("rail")]:
            seen = []
            for k in rl.iter():
                if k.tag == "a" and "data-to" in k.at:
                    to, lt = k.at["data-to"], k.text()
                    tg = ids.get(to)
                    need(to not in seen, "the side rail links twice to " + to)
                    seen.append(to)
                    if tg is None:
                        need(False, "the side rail links '%s' to nothing on the view" % lt[:40])
                        continue
                    if k.has("pick"):
                        h = tg.first(lambda x: x.tag in ("h3", "h4"))
                        need(h is not None and wtoks(h.text()) == wtoks(lt), "the side rail names a pick '%s', but its item is titled '%s'" % (lt[:50], h.text()[:50] if h else "nothing"))
                    else:
                        # The section's title: its eyebrow, its toggle's summary, or its callout's bold title.
                        e = tg.first(lambda x: x.has("eyebrow") or x.tag == "summary" or (x.tag == "b" and x.up.has("fu")))
                        et, lw = wtoks(e.text() if e else ""), wtoks(lt)
                        NEG = {"no", "not", "never", "without", "nor", "longer", "none"}
                        short_ = len(et) >= 5 and len(et) > len(lw) + 2 and len(lw) >= 2 and et[:1] == lw[:1] and set(lw) <= set(wtoks(tg.text())) \
                            and (NEG & set(et)) <= set(lw)
                        need(bool(lw) and ((et[:len(lw)] == lw and (len(lw) == len(et) or len(lw) >= 2)) or short_), "the side rail names a section '%s', but the section is titled '%s'" % (lt[:50], (e.text() if e else "nothing")[:50]))
            def rail_words(n, ok=False):
                # Text in the rail is read only inside a link to the view, the key, or the rail's own title.
                if isinstance(n, str):
                    if n.strip() and not ok:
                        need(False, "the side rail holds words that are not a link to the view: " + n.strip()[:60])
                    return
                if n.tag == "a":
                    need("data-to" in n.at, "the side rail holds a link that does not open a part of the view: " + n.text()[:60])
                    ok = True
                if n.has("key"):
                    ok = True
                if n.has("eyebrow") and n.has("ink"):
                    need(n.text() in ("In this edition", "On this page"), "the side rail's title reads '%s', not In this edition or On this page" % n.text()[:40])
                    ok = True
                for c_ in n.kids:
                    rail_words(c_, ok)
            rail_words(rl)

        # Run data the page script prints in the footer: who ran it in the kit's wording, and the version alone.
        # Read from the parsed view tag, as a browser reads it (any quoting or case, the first of a repeated name).
        vb_ = B()
        vb_.feed(mv.group(0))
        vb_.close()
        vn_ = vb_.root.kids[0] if vb_.root.kids and isinstance(vb_.root.kids[0], N) else None
        need(vn_ is not None and not getattr(vn_, "dup", False), "the view's own tag cannot be read once, as a browser reads it (missing or a repeated attribute)")
        vat = dict(vat, **{k: v for k, v in (vn_.at.items() if vn_ is not None else []) if k in ("data-by", "data-version")})
        if "data-by" in vat:
            need(vat["data-by"].strip() in ("a run with the operator", "a scheduled run"), "the view's data-by, printed in the footer, reads '%s', not 'a run with the operator' or 'a scheduled run'" % vat["data-by"][:60])
        if "data-version" in vat:
            need(bool(re.fullmatch(r"v\d+(?:\.\d+)*", vat["data-version"].strip())), "the view's data-version, printed in the footer, holds more than a version: " + vat["data-version"][:60])
        for n in V.iter():
            # The back link names its parent, a Copy button shows only its icon.
            if n.tag == "a" and n.has("back"):
                need(n.text() == ("Competitors" if isp else "All editions"), "the back link reads '%s', not '%s'" % (n.text()[:60], "Competitors" if isp else "All editions"))
            if n.tag == "button" and n.has("cp"):
                need(not n.text(), "a Copy button shows words: " + n.text()[:60])
            # The kit draws no form field in a view: a value, placeholder or label would be words the run never stored.
            if n.tag in ("input", "select", "option", "textarea"):
                need(False, "a form field (%s) inside the view" % n.tag)
            for at_ in ("value", "placeholder", "label"):
                if re.search(r"\w", n.at.get(at_, "")):
                    need(False, "words in a %s attribute inside the view: %s" % (at_, n.at[at_][:60]))
            # A cut-off story name shows its data-full as a popup: it must be the name itself.
            if n.has("sn") and "data-full" in n.at:
                need(" ".join(n.at["data-full"].split()) == n.text(), "a story name's popup reads '%s', not the name '%s'" % (n.at["data-full"][:60], n.text()[:60]))

        # The view's footer, outside its sections: who ran it (data-by) and the kit's credit line, nothing else.
        for f_ in [x for x in V.iter() if x.tag == "footer" and sec_of(x) is None]:
            fw = set(wtoks(vat.get("data-by", ""))) | {"by", "made", "with", "competitive", "intelligence", "v", "an", "open", "source", "system", "license", "see", "it", "on", "github", "a", "run", "the", "operator"}
            extra_ = [w for w in wtoks(f_.text()) if w not in fw and not re.fullmatch(r"v?\d+", w)]
            need(not extra_, "the footer holds words beyond who ran it and the credit line: " + " ".join(extra_)[:60])

        # Read dates (C4): on an edition the run reads its sources on its own date; on a profile each point shows
        # its own stored Read date.
        pts = {}
        if isp:
            for blk in re.split(r"(?m)^(?=#{3,4} )", body_src)[1:]:
                tl = re.match(r"#{3,4} (.+)", blk).group(1)
                rd_ = re.search(r"(?m)^- Read: (\S+)", blk)
                pts.setdefault(" ".join(wtoks(tl)), []).append(dmy(rd_.group(1))[0] if rd_ and dmy(rd_.group(1)) else None)
        # Every "Read <date>" in a source line, in any part or case, is a Read date.
        reads = []
        for sl_ in [x for x in V.iter() if x.has("src")]:
            # A source's own date note in its tooltip ("Undated, read 19 Oct") is the tooltip's, checked above.
            def bare(n):
                return " ".join((k if isinstance(k, str) else ("" if k.has("pop") else bare(k))) for k in n.kids)
            bt = " ".join(bare(sl_).split())
            for m_ in re.finditer(r"(?i)\bread\s+(" + DM + ")", bt):
                reads.append((sl_, m_.group(0)))
            # A Read date in any other form ("Read 2026-11-29", "Read Nov 29") is not how the kit writes it.
            for m_ in re.finditer(r"(?i)\bread\s+(\S+)", bt):
                if re.search(r"\d|^(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", m_.group(1), re.I) and not re.match(r"(?i)read\s+" + DM, bt[m_.start():]):
                    need(False, "a Read date not written as the page kit writes it ('Read 10 Sep 2026'): " + bt[m_.start():m_.start() + 30])
        for sp, rtxt in reads:
            ds = dmy(rtxt)
            if not isp:
                need(len(ds) == 1 and pubd is not None and same(ds[0], pubd), "a source line reads '%s', not the run's date %s" % (rtxt[:30], "%d %s" % (pub.day, MON[pub.month - 1].capitalize()) if pub else "?"))
            else:
                it = next((x for x in sp.ups() if x.tag == "article" or x.has("it")), None)
                h = it.first(lambda x: x.tag in ("h3", "h4")) if it is not None else None
                st_ = pts.get(" ".join(wtoks(h.text())), []) if h is not None else []
                need(len(ds) == 1 and any(s_ is not None and same(ds[0], s_) for s_ in st_), "a source line reads '%s', but the point '%s' stores Read %s" % (rtxt[:30], h.text()[:40] if h else "?", ", ".join("%d %s" % (s_[0], MON[s_[1] - 1]) for s_ in st_ if s_) or "nothing"))
    if kit and not t.startswith("---\n"):
        # A toggle titled other than Details (the monthly Working record, design-system.md I4) holds reader content, not
        # an item's note: it is read back as its title line and its content, open, and compared like any section.
        def opened(x):
            while True:
                m = re.search(r"(?is)<details\b[^>]*>\s*<summary\b[^>]*>(?!\s*Details\s*</summary>)(.*?)</summary>", x)
                if not m:
                    return x
                depth, k, e_start = 1, len(x), len(x)
                for e in re.finditer(r"(?i)<(/?)details\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        e_start, k = m.end() + e.start(), m.end() + e.end()
                        break
                x = x[:m.start()] + "<div><p>" + m.group(1) + "</p>" + x[m.end():e_start] + "</div>" + x[k:]
        raw = opened(raw)
    if kit and not t.startswith("---\n"):
        # Blocks an edition draws in their own form (docs/design-system.md, section 5) are read back into the stored
        # form before any comparison, so a dropped or changed part still fails.
        def whole(x, start):
            # The element opening at start, to its own closing tag.
            m = re.match(r"<(\w+)\b", x[start:])
            depth, k = 1, len(x)
            for e in re.finditer(r"<(/?)" + m.group(1) + r"\b[^>]*>", x[start + m.end():]):
                depth += -1 if e.group(1) else 1
                if depth == 0:
                    k = start + m.end() + e.end()
                    break
            return k
        def cut_cls(x, cls):
            while True:
                m = re.search(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?' + cls + r'(?:\s[^"]*)?"[^>]*>', x)
                if not m:
                    return x
                x = x[:m.start()] + x[whole(x, m.start()):]
        txt = lambda x: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split())
        DATE = r"\b\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}\b|\b\d{4}-\d{2}-\d{2}\b"
        # Stories that built (L3): Story, Signals, Status; under the name the latest step and "N competitors" with
        # their names in a tooltip. Stored: - **<story>**, step <n>: <latest step>. Told by <A> and <B>. <Status>.
        def sty(m):
            tb = m.group(0)
            th = [txt(c) for c in re.findall(r"(?is)<th\b[^>]*>(.*?)</th>", tb)]
            need(th == ["Story", "Signals", "Status"], "Stories that built: the stories table has the columns %s, not Story, Signals, Status" % ", ".join(th))
            out = ""
            for r_ in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", re.sub(r"(?is)<thead\b.*?</thead>", "", tb)):
                c = re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r_)
                if len(c) != 3:
                    need(False, "Stories that built: a row has %d cells, not 3" % len(c))
                    continue
                # The narrow-screen line repeats the Signals and Status cells, word for word.
                # Every element carrying the class nar is read, whatever its tag or other classes: exactly one, a plain
                # <span class="nar">, whose words repeat the Signals and Status cells.
                nar, cell = [], c[0]
                while True:
                    mn = re.search(r'<(\w+)\b[^>]*class="([^"]*\bnar\b[^"]*)"[^>]*>', cell)
                    if not mn:
                        break
                    en_ = whole(cell, mn.start())
                    nar.append((mn.group(1).lower(), mn.group(2).split(), txt(cell[mn.start():en_])))
                    cell = cell[:mn.start()] + cell[en_:]
                sig_, st_ = txt(c[1]), txt(c[2])
                need(len(nar) == 1, "Stories that built: a row needs one narrow-screen line, not %d" % len(nar))
                need(all(tg == "span" and cl == ["nar"] and x == "%s signal%s · %s" % (sig_, "" if sig_ == "1" else "s", st_) for tg, cl, x in nar), "Stories that built: the narrow-screen line differs from the Signals and Status cells: %s" % " | ".join(x for _, _, x in nar)[:60])
                names = [txt(b) for pop in re.findall(r'(?is)<span class="pop">(.*?)</span>\s*</span>', cell) for b in re.findall(r"(?is)<b>(.*?)</b>", pop)]
                plain = txt(cut_cls(cell, "pop"))
                nm = re.search(r'(?is)<(\w+)\b[^>]*class="cn"[^>]*>(.*?)</\1>', cell)
                name = txt(nm.group(2)) if nm else ""
                n = re.search(r"(?:\s*·\s*)?\b(\d+) competitors?\s*$", plain)
                need(bool(nm) and bool(n), "Stories that built: a row needs the story name, then its latest step and 'N competitors': %s" % plain[:60])
                need(not n or int(n.group(1)) == len(names), "Stories that built: '%s' says %s competitors but its tooltip names %d" % (name, n.group(1) if n else "?", len(names)))
                step = plain[len(name):n.start() if n else len(plain)].strip(" ·") if plain.startswith(name) else plain
                need(not re.search(DATE, step), "Stories that built: a date under the story name '%s': %s" % (name, step[:60]))
                told = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else "".join(names)
                out += "<p><b>%s</b>, step %s: %s. Told by %s. %s.</p>" % (name, txt(c[1]), step.rstrip("."), told, txt(c[2]))
            return out
        raw = re.sub(r'(?is)<table class="tb sty">.*?</table>', sty, raw)
        # Theme Watch (I1 per active theme, C6 for quiet and unread themes) is read back into its stored table, rows
        # in the order the page draws them: active themes, then quiet ones, then the themes not read.
        TWH = ["Theme watch", "Activity this cycle", "Since last cycle", "Reading"]
        GAPW = r"(?:Not scanned|Stopped early|Could not be read|Not confirmed|Missing)\b"
        def tw(m):
            blk = m.group(0)
            rows_ = []
            for art in re.findall(r"(?is)<article\b.*?</article>", blk):
                # The copy button is an icon: any words in it are text a reader sees that the stored row does not hold.
                need(all(not txt(b_) for b_ in re.findall(r"(?is)<button\b.*?</button>", art)), "Theme Watch: words inside a button: %s" % " ".join(txt(b_) for b_ in re.findall(r"(?is)<button\b.*?</button>", art))[:60])
                art = re.sub(r"(?is)<button\b.*?</button>", "", art)
                # One title, at most one meta line, at most one facts list, each fact named once.
                nti = re.findall(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art)
                nme = re.findall(r'(?is)<div\b[^>]*class="[^"]*\bmeta\b[^"]*"', art)
                need(len(re.findall(r'class="[^"]*\bdot\b', art)) <= 1, "Theme Watch: '%s' draws more than one threat dot" % txt((re.findall(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art) or ["?"])[0]))
                nfa = re.findall(r'(?is)<dl\b', art)
                dts = [txt(x) for x in re.findall(r"(?is)<dt\b[^>]*>(.*?)</dt>", art)]
                need(len(re.findall(r"(?is)<dd\b", art)) == len(dts), "Theme Watch: '%s' has a fact value with no fact name of its own" % (txt(re.search(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art).group(1)) if re.search(r"(?is)<h[3-6]\b", art) else "?"))
                need(len(nti) == 1 and len(nme) <= 1 and len(nfa) <= 1 and len(dts) == len(set(dts)), "Theme Watch: '%s' must hold one title, one meta line and one facts list, each fact once: %d titles, %d meta lines, %d facts lists, facts %s" % (txt(nti[0]) if nti else "?", len(nti), len(nme), len(nfa), ", ".join(dts)))
                ti_ = re.search(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art)
                me = re.search(r'(?is)<div class="meta">(.*?)</div>', art)
                parts = [txt(x) for x in re.findall(r"(?is)<span\b[^>]*>(.*?)</span>", me.group(1))] if me else []
                marks_ = [x for x in parts if x in ("Talk", "Implement")]
                lv = [re.fullmatch(r"(High|Moderate|Low) threat ([1-5])", x) for x in parts]
                lv = [x for x in lv if x]
                new = "New signal" in parts
                need(len(parts) == len(marks_) + len(lv) + new and len(marks_) <= 1 and len(lv) == 1, "Theme Watch: the meta line of '%s' must be Talk or Implement, the threat, then New signal: %s" % (txt(ti_.group(1)) if ti_ else "?", " | ".join(parts)))
                if lv:
                    band = {"1": "Low", "2": "Low", "3": "Moderate", "4": "High", "5": "High"}[lv[0].group(2)]
                    need(band == lv[0].group(1), "Theme Watch: '%s' is not the level of %s" % (lv[0].group(0), lv[0].group(2)))
                facts = dict((txt(a_), txt(b_)) for a_, b_ in re.findall(r"(?is)<dt\b[^>]*>(.*?)</dt>\s*<dd\b[^>]*>(.*?)</dd>", art))
                need(set(facts) <= {"Activity this cycle", "Since last cycle"}, "Theme Watch: '%s' shows facts other than Activity this cycle and Since last cycle: %s" % (txt(ti_.group(1)) if ti_ else "?", ", ".join(facts)))
                # Nothing else may sit in the item: what the stored row does not hold must not be on the page.
                rest_ = re.sub(r"(?is)<h[3-6]\b[^>]*>.*?</h[3-6]>|<div class=\"meta\">.*?</div>|<p>.*?</p>|<dl class=\"facts\">(?:\s*<dt\b[^>]*>.*?</dt>\s*<dd\b[^>]*>.*?</dd>)*\s*</dl>", " ", art, count=0)
                need(not txt(rest_), "Theme Watch: '%s' holds text that is not its title, meta line, reading or facts: %s" % (txt(ti_.group(1)) if ti_ else "?", txt(rest_)[:60]))
                need(not (new and "Since last cycle" in facts), "Theme Watch: a new signal shows no Since last cycle")
                body_ = " ".join(txt(x) for x in re.findall(r"(?is)<p>(.*?)</p>", re.sub(r"(?is)<dl\b.*?</dl>", "", art)))
                mk = ({"Talk": "🗣️ Talk · ", "Implement": "🔧 Implement · "}[marks_[0]] if marks_ else "") + (
                    "%s %s %s/5 · " % ({"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(1)], lv[0].group(1), lv[0].group(2)) if lv else "")
                rows_.append([txt(ti_.group(1)) if ti_ else "", facts.get("Activity this cycle", ""), "New signal" if new else facts.get("Since last cycle", ""), mk + body_])
            outer = re.sub(r"(?is)<article\b.*?</article>", "", blk[blk.find(">") + 1:blk.rfind("</div>")])
            need(not txt(re.sub(r'(?is)<p class="gl">.*?</p>', " ", outer)), "Theme Watch: text outside its items and grey lines: %s" % txt(re.sub(r'(?is)<p class="gl">.*?</p>', " ", outer))[:60])
            # Unread themes are gap lines stored under the table (one per opening word and reason): read back as
            # the same lines after it, in order.
            after = ""
            for g in re.findall(r'(?is)<p class="gl">(.*?)</p>', outer):
                alert = "#i-alert" in g
                g = txt(g)
                q = re.match(r"Quiet this cycle: (.+?)\.?$", g)
                if q and not alert and not after:
                    rows_ += [[n_.strip(), "Nothing this cycle", "", "⚪ Quiet"] for n_ in q.group(1).split(", ")]
                elif alert and re.match(GAPW + r"(?:, [^:]+)?: \S", g):
                    after += "<p>%s</p>" % html.escape(g)
                else:
                    need(False, "Theme Watch: a grey line that is neither the quiet themes nor a gap line after them: %s" % g[:60])
            return "<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % ("".join("<th>%s</th>" % h for h in TWH), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % html.escape(c) for c in r_) for r_ in rows_)) + after
        if re.search(r'<div class="tw">', raw):
            while True:
                m_ = re.search(r'<div class="tw">', raw)
                if not m_:
                    break
                e_ = whole(raw, m_.start())
                raw = raw[:m_.start()] + tw(type("M", (), {"group": lambda self, *_: raw[m_.start():e_]})()) + raw[e_:]
            # The stored rows in the same order: active, then quiet.
            def order(m):
                ls = m.group(0).splitlines(True)
                hd, rest = ls[:2], ls[2:]
                act = next((i for i, c in enumerate(hd[0].strip().strip("|").split("|")) if c.strip().lower().startswith("activity")), 1)
                def kind_(l):
                    c = [x.strip() for x in l.strip().strip("|").split("|")]
                    if any(re.match(r"\W*" + GAPW, re.sub(r"[*_`]", "", x)) for x in c[1:]):
                        return 2
                    return 1 if act < len(c) and re.match(r"\W*Nothing\b", c[act]) else 0
                return "".join(hd + sorted(rest, key=kind_))
            t = re.sub(r"(?m)^\|\s*\**Theme[^\n]*\n\|[\s|:-]+\n(?:\|[^\n]*\n?)*", order, t)
    kit_src, kit_page = t, raw
    # The score legend line (rules/language-guidelines.md, score legend): only its marks and their short meanings, nothing else.
    LEGSEG = r"(?:(?:🗣|🔧|🔴|🟡|⚪|✅|🟠|◽)\ufe0f? ?)?(?:Talk|Implement|High|Moderate|Low|Self-declared|Independent, verified|Independent|Confirmed|Reported|Inferred)(?:: [^·.()\n]{1,60}| \([^·.()\n]{1,30}\)| \d(?:-\d)?)?\.?"
    islegend = lambda x: bool(re.fullmatch(r"🗣\ufe0f? ?Talk\b.*", re.sub(r"[*_]", "", x).strip())) and bool(re.fullmatch(LEGSEG + r"(?: · " + LEGSEG + r")+", re.sub(r"[*_]", "", x).strip()))
    # A verdict is compared on its mark and words: case, emphasis and the comma after the mark are not compared.
    vnorm = lambda x: " ".join(re.sub(r"^(Talk|Implement)\s*[,:;.]?\s*", r"\1 ", re.sub(r"[*_`]", "", x).strip()).lower().split())
    if kit:
        raw = re.sub(r'(?is)(<section\b[^>]*class="sec"[^>]*>)\s*<p class="eyebrow">(.*?)</p>', r"\1<h2>\2</h2>", raw)
        raw = re.sub(r'(?is)<h4\b[^>]*>\s*<a\b[^>]*class="cn"[^>]*>(.*?)</a>\s*</h4>', r"<h3>\1</h3>", raw)
        if t.startswith("---\n"):
            # A profile view. Its top (name, marks, last scan, lede, facts) draws the profile's fields: it is the header.
            # Where we win and Do not fight here are titled blocks; a point's title is its own line (h4, or a label).
            # The Stories section is drawn from the stories store, not from the profile, so it is not compared.
            raw = re.sub(r"(?is)<footer\b.*?</footer>|<aside\b.*?</aside>", "", raw)
            raw = re.sub(r'(?is)<section\b[^>]*id="[^"]*--stories"[^>]*>.*?</section>', "", raw)
            first = re.search(r'(?is)<section\b[^>]*class="sec', raw)
            if first:
                raw = "<header>" + raw[:first.start()] + "</header>" + raw[first.start():]
            raw = re.sub(r'(?is)(<section\b[^>]*>)\s*<div class="fu win[^"]*">\s*(?:<button\b.*?</button>)?\s*<b>(.*?)</b>', r"\1<h2>💚 \2</h2><div>", raw)
            raw = re.sub(r'(?is)(<section\b[^>]*>)\s*<div class="fu nof[^"]*">\s*(?:<button\b.*?</button>)?\s*<b>(.*?)</b>', r"\1<h2>⚠ \2</h2><div>", raw)
            # A bet (Bets reading, I1) holds its parts under labels (How we know, How committed they are): they are
            # its bold lines, not point titles.
            raw = re.sub(r'(?is)<article class="it bet">.*?</article>', lambda m: re.sub(r'(?is)<p class="lab">(.*?)</p>', r"<p>\1</p>", m.group(0)), raw)
            raw = re.sub(r'(?is)<p class="lab">(.*?)</p>', r"<h3>\1</h3>", raw)
            # A decision's title is its first sentence (ending at a full stop or a question mark), or all of it.
            raw = re.sub(r'(?is)<div class="fu[^"]*">\s*(?:<button\b.*?</button>)?\s*<b>(?:Decided|Open decision)</b>\s*(.*?(?:\?(?=\s|<)|(?=\.\s)|(?=\s*</div>)))\.?', r'<div><h3>\1</h3>', raw)
            raw = re.sub(r"(?is)<h4\b[^>]*>(.*?)</h4>", r"<h3>\1</h3>", raw)
            def clm(m):
                out = ""
                for r_ in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", m.group(1)):
                    c = re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r_)
                    if len(c) >= 2:
                        src = re.search(r'(?is)<div class="src">.*</div>', c[0])
                        claim = re.sub(r'(?is)<span class="d0">.*?</span>|<div class="src">.*</div>', "", c[0])
                        mark = re.search(r"\b(Talk|Implement)\b", re.sub(r"<[^>]+>", " ", c[1]))
                        out += "<h3>%s</h3><p>%s</p><div>%s</div>" % (claim, "Claim mark: " + mark.group(1) if mark else "", src.group(0) if src else "")
                return out
            raw = re.sub(r'(?is)<table class="tb clm">(.*?)</table>', clm, raw)
        def meta(m):
            x = html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))
            ti = re.search(r"\b(Talk|Implement)\b", x)
            th = re.search(r"\b(High|Moderate|Low) threat (\d)\b", x)
            if ti and not th and kit and t.startswith("---\n") and not re.search(r"\b(?:Self-declared|Independent)\b", x):
                return "<p>Mark: %s</p>" % ti.group(1)
            if th and not ti and kit and t.startswith("---\n"):
                return "<p>Threat: %s %s/5</p>" % (th.group(1), th.group(2))
            if not (ti and th):
                return m.group(0)
            return "<p>%s %s · %s %s %s/5</p>" % ({"Talk": "🗣️", "Implement": "🔧"}[ti.group(1)], ti.group(1), {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[th.group(1)], th.group(1), th.group(2))
        raw = re.sub(r'(?is)<div class="meta">(.*?)</div>', meta, raw)
        # A Reality check verdict is drawn as its mark, then its words (v3w, v3s): read back as the stored Verdict line.
        raw = re.sub(r'(?is)<p class="v3w">(.*?)</p>\s*(?:<p class="v3s">(.*?)</p>)?', lambda m: "<p>Verdict: %s</p>" % vnorm(html.unescape(re.sub(r"<[^>]+>", " ", m.group(1) + " " + (m.group(2) or "")))), raw)
        raw = re.sub(r'(?is)<div class="fr">\s*<span class="sw[^"]*">(.*?)</span>\s*<p>(.*?)</p>\s*</div>', r"<p>\1 · \2</p>", raw)
        def cmp(m):
            rows = re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", m.group(1))
            # A link in a row (a Who owns whom source) reads as it is stored, [name](address).
            mdl = lambda c: re.sub(r'(?is)<a\b(?![^>]*class="cn")[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', lambda k: "[%s](%s)" % (re.sub(r"<[^>]+>", "", k.group(2)).strip(), k.group(1)), c)
            cells = lambda r: [re.sub(r"\s+,", ",", " ".join(html.unescape(re.sub(r"<[^>]+>", " ", mdl(c))).split())) for c in re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r)]
            # An Other competitors row: every name it gives is its own link to its own profile anchor.
            txt = lambda x: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split())
            for r in rows:
                tds = re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r)
                if len(tds) < 2 or not re.search(r"\b(Quiet|Unconfirmed)\s*$", txt(tds[1])):
                    continue
                names = [x.strip() for x in txt(tds[0]).split(",") if x.strip()]
                lk = [(h, txt(n)) for h, n in re.findall(r'(?is)<a\b(?=[^>]*class="cn")[^>]*href="[^"#]*#([^"]*)"[^>]*>(.*?)</a>', tds[0])]
                own = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
                need([n for _, n in lk] == names and all(h == own(n) for h, n in lk),
                     "Other competitors: each name in the row '%s' needs its own link to its own profile" % ", ".join(names)[:80])
            return "".join("<p>%s</p>" % " · ".join(cells(r)) for r in rows)
        raw = re.sub(r'(?is)<table class="tb cmp">(.*?)</table>', cmp, raw)
        # The page's own key (side rail) and footer stand in for the stored legend line and closing stamp.
        t = re.sub(r"(?m)^\*?Legend:?\*?[^\n]*\n", "", t)
        head, sep, rest = t.partition("\n## ")
        head = "".join(l for l in head.splitlines(True) if not islegend(l))
        t = head + sep + rest
        t = re.sub(r"(?m)^[*_]?(?:Created )?(?:\d{1,2} [A-Z][a-z]+|[A-Z][a-z]+ \d{1,2},) \d{4} · v[\d.]+(?: · [^\n]*?)?[*_]?\s*$", "", t)
    if kit and not t.startswith("---\n"):
        # An edition's certainty is drawn as its word with a tooltip (Confirmed, Reported, Inferred); the chip's emoji is not drawn.
        # An "Independent, verified" origin is drawn as Independent with the word Confirmed. The words must match in order.
        cw = lambda x: [m.group(1) or "Confirmed" for m in re.finditer(r"(?:✅|🟠|◽)\ufe0f?\s*(Confirmed|Reported|Inferred)\b|\[Independent, verified\](?![^\n]*?(?:✅|🟠|◽))", x)]
        pw = re.findall(r"(?is)<u>\s*(Confirmed|Reported|Inferred)\s*</u>", raw)
        need(cw(t) == pw, f"certainty differs between source and rendered: source {cw(t)} vs rendered {pw}")
        t = re.sub(r"(?:✅|🟠|◽)\ufe0f?\s*(?=Confirmed\b|Reported\b|Inferred\b)", "", t)
    if kit and t.startswith("---\n"):
        # What they are is the profile's lede, drawn at the top of the view: its words must be there.
        wta = re.search(r"(?ms)^## [^\n]*What they are[^\n]*\n(.*?)(?=^## |^#{2,4} (?:\*\*)?[^\w\n*]*(?:Working record\b|Signal history)|\Z)", t)
        if wta:
            top = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw.split("</header>")[0])).split())
            # A --- divider is not reader text. An aside in the section (a decision note) is drawn in the top too, as its own block.
            flat = lambda x: " ".join(re.sub(r"[*_`\\]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x)).split())
            # A date reads the same whatever its form: the page draws "October 23, 2026" as "23 Oct 2026".
            _mo = "January February March April May June July August September October November December".split()
            _mi = lambda w: next(i for i, m in enumerate(_mo) if m.lower().startswith(w.lower()[:3])) + 1
            _md = r"(?:%s)[a-z]*" % "|".join(m[:3] for m in _mo)
            _dates = lambda x: re.sub(r"\b(\d{1,2}) (%s)\.? (\d{4})\b" % _md, lambda m: "%s-%02d-%02d" % (m.group(3), _mi(m.group(2)), int(m.group(1))),
                                      re.sub(r"\b(%s)\.? (\d{1,2}), (\d{4})\b" % _md, lambda m: "%s-%02d-%02d" % (m.group(3), _mi(m.group(1)), int(m.group(2))), x))
            _flat0 = flat
            flat = lambda x: _dates(_flat0(x))
            body = re.sub(r"(?m)^---\s*$", "", wta.group(1))
            parts = re.split(r"(?s)<aside>.*?</aside>", body)
            parts += ["\n".join(l for l in a.splitlines() if l.strip() and not re.fullmatch(r"[^\w\s]{1,3}", l.strip()))
                      for a in re.findall(r"(?s)<aside>(.*?)</aside>", body)]
            topf = flat(top)
            need(all(flat(x) in topf for x in parts), "What they are is not drawn at the top of the profile view")
            t = t[:wta.start()] + t[wta.end():]
            t = re.sub(r"(?m)^## [^\n]*What they are[^\n]*\n", "", t)
    profile, header, fields = t.startswith("---\n"), "", []
    if profile:
        # Frontmatter keys may be the contract's field names or their snake_case form; both read the same.
        # A store built before a field was renamed still reads under the new name (docs/data-contract.md, Renamed fields).
        OLD = {"tier": "group", "tier_rationale": "group_rationale", "latest_move_on": "latest_signal_on", "latest_move": "latest_signal", "latest_move_graded": "latest_signal_graded"}
        fm = lambda x: [(OLD.get(s, s), v) for s, v in ((re.sub(r"[^a-z0-9]+", "_", k.strip().strip('"').lower()).strip("_"), v) for k, v in re.findall(r'^("?[^":\n]+"?)[ \t]*:[ \t]*(.*)$', x, re.M))]
        fields = fm(t.split("\n---\n", 1)[0])
        rfields = []
        if raw.startswith("---\n"):
            # A File export: its fields are frontmatter too.
            rfields = fm(raw.split("\n---\n", 1)[0])
            raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
        m = re.search(r"(?is)<header\b.*?</header>", raw)
        header = m.group(0) if m else ""
        # A competitor profile: its fields live outside the body (frontmatter in the source, the page header on a Claude page, properties on Notion), so only the body is compared.
        t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
        raw = re.sub(r"(?is)<header\b.*?</header>", "", raw)
        # The latest-signal fields should match the newest Signal history row, when the profile has that table. They are
        # derived fields, never required for a profile to be well shaped (docs/data-contract.md), and the page draws them
        # as stored: a mismatch is a TO FIX line for the next run that changes the profile, not a parity fault.
        fd = {k: v.strip().strip('"') for k, v in fields}
        sh = re.search(r"(?s)^## [^\n]*Signal history\n(.*?)(?=^## |\Z)", t, re.M)
        srows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in (sh.group(1) if sh else "").splitlines() if re.match(r"\|\s*\d{4}-\d{2}-\d{2}\s*\|", l)]
        if srows and "latest_signal_on" in fd:
            top = max(srows, key=lambda c: c[0])
            if [fd.get("latest_signal_on", ""), fd.get("latest_signal", ""), fd.get("latest_signal_graded", "")] != [top[0], top[2], top[3]]:
                notes.append(f"TO FIX: latest-signal fields differ from the newest Signal history row: {top[0]}, {top[2]}, {top[3]}. Fix: the next run that changes the profile rewrites them from that row")
    # On a profile, Signal history and the Working record are kept for the system, not drawn as reader sections (competitor-profile-template.md), so parity skips them: their headings, rows, links and callouts. Other outputs keep every section.
    # A store still in the old form (competitor-profile-template.md, Moving to the item shape) can hold them under a lower
    # heading, such as "#### **Working record: ...**" then "### Signal history": cut from there to the next reader section.
    UNDRAWN = r"#{2,4} (?:\*\*)?[^\w\n*]*(?:Working record\b(?=[^\w\n]*(?::|$))|Signal history\s*(?:\*\*)?[ \t]*$)"
    undrawn = lambda x: re.sub(r"(?ms)^" + UNDRAWN + r"[^\n]*\n.*?(?=^#{1,2} (?!(?:\*\*)?[^\w\n*]*(?:Working record\b|Signal history))|\Z)", "", x)
    if profile:
        # On Notion they sit in one closed toggle at the bottom of the profile page, titled Working record (read-layer-adapters.md).
        raw = re.sub(r"(?is)<(details|toggle)\b[^>]*>\s*(?:<summary\b[^>]*>)?\s*Working record\b.*</\1>", "", raw)
    if profile:
        t, raw = undrawn(t), undrawn(raw)
    if kit and profile:
        # The old form keeps Where we win and Do not fight here as Notion asides (an emoji line, a bold title, then bold
        # point labels): read as the item form the page draws (C2, C3), a section with its points under it.
        def oldaside(m):
            inner_ = re.sub(r"^\s*[\U0001F000-\U0001FAFF\u2600-\u27BF]\ufe0f?\s*\n", "", m.group(1))
            ti_ = re.match(r"\s*\*\*(Where we win|Do not fight here)\*\*\s*\n", inner_)
            if not ti_:
                return inner_
            body_ = re.sub(r"(?m)^\*\*([^*\n]+)\*\*\s*$", r"### \1", inner_[ti_.end():])
            return "## %s %s\n%s" % ("💚" if ti_.group(1) == "Where we win" else "⚠️", ti_.group(1), body_)
        oldasides = lambda x: re.sub(r"(?ms)^<aside>\s*\n(.*?)^</aside>[ \t]*$", oldaside, x)
        t = oldasides(t)
    # A Notion page (its body as the Notion API returns it) or a Claude doc (exported as Markdown), told from the render
    # itself: Notion writes its own tags (<span color=...>, <callout>, <toggle>, <table header-row=...>, <p />); a doc
    # writes its section titles in bold (## **Title**) and no HTML block tags. The five blocks with a drawn form of their
    # own (flash What users actually say; monthly Stories that built, Who owns whom, Theme Watch; profile Bets reading)
    # are drawn there from the read layer guide's pieces (templates/read-layer-adapters.md). Each is read back into its
    # stored form, as for a Claude page, and compared line by line, word by word, so a dropped or changed row, quote,
    # score or tag fails. A Theme Watch drawn as a Notion <table> is not one of these forms: it is read as drawn and
    # fails, as on main.
    lnotion = not kit and bool(re.search(r'<span color="|<callout\b|<toggle>|<table header-row=|^<p />', raw, re.M))
    ldoc = not kit and not lnotion and bool(re.search(r"(?m)^#{2,3} \*\*", raw)) and not re.search(r"(?i)<(?:html|body|section|div|article|h[1-6]|p)\b", raw)
    if lnotion:
        # The page body as Notion's fetch really returns it: <b> for bold, a grey line as <i><span color="gray">, split
        # into several spans around each link and line break, \[ \] escapes, chips as <code>, an OKR line in
        # <span color="blue">. Read into one form first: bold as **, each grey line one <span color="gray">*...*</span>.
        GSEG = r'<i><span color="gr[ae]y">(?:(?!</span>).)*</span></i>|\[<i><span color="gr[ae]y">(?:(?!</span>).)*</span></i>\]\([^)\s]*\)|<span color="gr[ae]y"><br\s*/?></span>'
        def grun(m):
            x = re.sub(r'<span color="gr[ae]y"><br\s*/?></span>', "\n", m.group(0))
            x = re.sub(r'<i><span color="gr[ae]y">((?:(?!</span>).)*)</span></i>', r"\1", x)
            return "<br>".join('<span color="gray">*%s*</span>' % p_.strip() for p_ in x.split("\n") if p_.strip())
        raw = re.sub(r"(?:%s)+" % GSEG, grun, raw)
        raw = re.sub(r"(?s)<b>(.*?)</b>", r"**\1**", raw)
        raw = re.sub(r"(?s)<code>(.*?)</code>", r"\1", raw)
        raw = re.sub(r'(?s)<span color="blue">(.*?)</span>', r"\1", raw)
        raw = raw.replace("\\[", "[").replace("\\]", "]")
    if ldoc:
        # A Claude doc as its Markdown export really returns it: the doc title as a "# " line and a byline (date and
        # author) under it, &#91; and \[ \] escapes, a quote's continuation lines without ">", each callout a one-cell
        # table. The title and byline are the doc's own, not the edition's; a callout is read as its cell's words.
        ls_, out_ = raw.split("\n"), []
        k_ = next((n for n, l in enumerate(ls_) if l.strip()), len(ls_))
        if k_ < len(ls_) and ls_[k_].startswith("# "):
            ls_ = ls_[k_ + 1:]
            k_ = next((n for n, l in enumerate(ls_) if l.strip()), len(ls_))
            if k_ < len(ls_) and re.fullmatch(r"[A-Z][a-z]{2,8}\.? \d{1,2}, \d{4} · \S.*", ls_[k_].strip()):
                ls_ = ls_[k_ + 1:]
        n = 0
        while n < len(ls_):
            s = ls_[n].strip()
            c1 = re.fullmatch(r"\|(.*)\|", s)
            if c1 and "|" not in c1.group(1).replace("\\|", "") and n + 1 < len(ls_) and re.fullmatch(r"\|\s*:?-{3,}:?\s*\|", ls_[n + 1].strip()):
                out_.append(c1.group(1).strip())
                n += 2
                continue
            if s and not s.startswith(">") and out_ and out_[-1].startswith(">") and out_[-1].rstrip().endswith("\\"):
                out_.append("> " + s)
            else:
                out_.append(ls_[n])
            n += 1
        raw = "\n".join(out_).replace("&#91;", "[").replace("&#93;", "]").replace("\\[", "[").replace("\\]", "]")
    if lnotion or ldoc:
        BGAP = r"(?:Not scanned|Stopped early|Could not be read|Not confirmed|Missing)\b"
        bold1 = lambda l: re.fullmatch(r"\*\*([^*]+)\*\*", l.strip().rstrip("\\").strip())
        def bgrey(l):
            # A grey line's words (Notion: <span color="gray">, italic inside; doc and stored: an italic line), or None.
            s = l.strip().rstrip("\\").strip()
            m = re.fullmatch(r'<span color="gr[ae]y">(.*)</span>', s)
            if m:
                s = m.group(1).strip()
            m2 = re.fullmatch(r"\*(?!\*)(.*?)(?<!\*)\*", s) or re.fullmatch(r"_(?!_)(.*?)(?<!_)_", s)
            return (m2.group(1) if m2 else s).strip() if (m or m2) else None
        bnorm = lambda l: " ".join((bgrey(l) if bgrey(l) is not None else l.strip().rstrip("\\").strip()).replace("\ufe0f", "").split())
        def blines(seg):
            # The render's lines, one per stored line: <br> and a doc's hard break split a line, a quote keeps its
            # marker on each line, empty paragraphs, callout tags and table rules drop. Each is (grey or not, words).
            out = []
            for l in seg:
                s = l.strip()
                if not s or s == "<p />" or re.match(r"</?callout\b", s) or re.fullmatch(r"\|[\s|:-]+\|?", s):
                    continue
                c1 = re.fullmatch(r"\|([^|]*)\|", s)
                if c1:
                    s = c1.group(1).strip()
                q = s.startswith(">")
                for k, p_ in enumerate(re.split(r"<br\s*/?>", s)):
                    p_ = p_.strip().rstrip("\\").strip()
                    if q:
                        # A continuation may already carry its own marker ("<br>> where"): one marker per line.
                        p_ = "> " + re.sub(r"^(?:>\s*)+", "", p_)
                    if p_ and p_ != ">":
                        out.append((bgrey(p_) is not None, bnorm(p_)))
            return out
        stored_ = lambda seg: [bnorm(l) for l in seg if l.strip() and l.strip() != "<p />"]
        def bstories(seg):
            # Stories that built, drawn as a table (Story, Signals, Status): under the name, the latest step and
            # "N competitors: names". Stored: - **<story>**, step <n>: <latest step>. Told by <A> and <B>. <Status>.
            j = "\n".join(seg)
            # Notion returns a table as <table> rows or, as its fetch does, as a pipe table; a doc always as a pipe table.
            htab = lnotion and bool(re.search(r"(?i)<tr\b", j))
            if htab:
                rows_ = [[x.strip() for x in re.findall(r"(?is)<t[dh]\b[^>]*>(.*?)</t[dh]>", tr)] for tr in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", j)]
            else:
                rows_ = [[x.strip() for x in l.strip().strip("|").split("|")] for l in seg if l.strip().startswith("|") and not re.fullmatch(r"\|[\s|:-]+\|?", l.strip())]
            rest_ = re.sub(r"(?is)<table\b.*?</table>", "", j) if htab else "\n".join(l for l in seg if not l.strip().startswith("|"))
            out = []
            if rows_:
                need([bnorm(x).replace("*", "") for x in rows_[0]] == ["Story", "Signals", "Status"], "Stories that built: the stories table has the columns %s, not Story, Signals, Status" % ", ".join(rows_[0]))
            for c in rows_[1:]:
                if len(c) != 3:
                    need(False, "Stories that built: a row has %d cells, not 3" % len(c))
                    continue
                m = re.fullmatch(r"\W*\*\*([^*]+)\*\*\s*<br\s*/?>\s*(.*)", c[0], re.S)
                sub_ = bnorm(m.group(2)) if m else ""
                n = re.fullmatch(r"(.*?) · (\d+) competitors?: (.+)", sub_)
                need(bool(m and n), "Stories that built: a row needs the story name, then its latest step and 'N competitors: names': %s" % bnorm(c[0])[:60])
                if not (m and n):
                    continue
                names = [x.strip() for x in n.group(3).split(",") if x.strip()]
                need(int(n.group(2)) == len(names), "Stories that built: '%s' says %s competitors but names %d" % (m.group(1), n.group(2), len(names)))
                told = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else "".join(names)
                out.append("- **%s**, step %s: %s. Told by %s. %s." % (m.group(1).strip(), bnorm(c[1]), n.group(1).rstrip("."), told, bnorm(c[2])))
            return out + [x for _, x in blines(rest_.splitlines())]
        def bowners(seg):
            # Who owns whom, drawn as title-pairs: the bold company and status, then the grey note.
            # Stored: - **<Company>** · <status> · <note, with its date>, [<source>](<url>).
            ls, out, k = blines(seg), [], 0
            while k < len(ls):
                g, x = ls[k]
                if not g and re.fullmatch(r"\*\*[^*]+\*\* · [^·]+", x) and k + 1 < len(ls) and ls[k + 1][0]:
                    out.append("- %s · %s" % (x, ls[k + 1][1]))
                    k += 2
                    continue
                out.append(x)
                k += 1
            return out
        def bbets(seg):
            # Bets reading, drawn as one item per bet: the bold bet, a grey meta line (evidence classes · distance),
            # its title-pairs, What it means for us as the blue callout, then the grey Read line.
            ls, out, cur = blines(seg), [], None
            for k, (g, x) in enumerate(ls):
                b = bold1(x)
                if b and not g and k + 1 < len(ls) and ls[k + 1][0] and not re.match(r"Read\b", ls[k + 1][1]):
                    cur = {"t": b.group(1), "m": None, "r": None, "p": []}
                    out.append(cur)
                    continue
                if cur is None:
                    out.append(x)
                    continue
                if g and cur["m"] is None and not cur["p"]:
                    cur["m"] = x
                elif g and re.fullmatch(r"Read:? \S+", x):
                    cur["r"] = x.split(None, 1)[1]
                else:
                    cur["p"].append(x)
            res = []
            for c in out:
                if isinstance(c, str):
                    res.append(c)
                    continue
                ev, _, ds = (c["m"] or "").rpartition(" · ") if " · " in (c["m"] or "") else (c["m"] or "", "", "")
                res += ["### " + c["t"]] + (["- Evidence: " + ev] if ev else []) + (["- Distance: " + ds] if ds else []) + (["- Read: " + c["r"]] if c["r"] else []) + c["p"]
            return res
        def bwatch(ls, i, side):
            # Theme Watch, from its title line: the stored table (rows active then quiet, as the page draws them) and the
            # gap lines under it. Drawn: one item per active theme (bold theme, grey meta line, reading, grey Activity
            # line), the quiet themes on one grey line, then the gap lines. Returns the end line and the stored form.
            j, tab, gaps = i + 1, [], []
            drawn = side == "r" and not any(l.strip().startswith("|") for l in ls[i + 1:i + 4] if l.strip())
            if not drawn:
                while j < len(ls) and (not ls[j].strip() or ls[j].strip().startswith("|") or (bgrey(ls[j]) is not None and re.match(r"\W*" + BGAP, bgrey(ls[j])))):
                    s = ls[j].strip()
                    if s.startswith("|"):
                        tab.append([x.strip() for x in s.strip("|").split("|")])
                    elif s:
                        gaps.append(bnorm(s))
                    j += 1
                head_, body_ = tab[:2], tab[2:]
                quiet_ = lambda c: len(c) > 1 and bool(re.match(r"\W*Nothing\b", c[1]))
                body_ = sorted(body_, key=quiet_)
            else:
                nxt = lambda k: next((m for m in range(k + 1, len(ls)) if ls[m].strip() and ls[m].strip() != "<p />"), len(ls))
                head_, body_, quiet = [["Theme watch", "Activity this cycle", "Since last cycle", "Reading"], ["---"] * 4], [], []
                while j < len(ls):
                    s = ls[j].strip()
                    if not s or s == "<p />":
                        j += 1
                        continue
                    g = bgrey(s)
                    b = bold1(s)
                    if b and nxt(j) < len(ls) and bgrey(ls[nxt(j)]) is not None and re.search(r"\bthreat \d\b", bgrey(ls[nxt(j)])):
                        k = nxt(j)
                        parts = [x.strip() for x in bgrey(ls[k]).replace("\ufe0f", "").split(" · ")]
                        mk = [re.sub(r"^\W+", "", x) for x in parts if re.sub(r"^\W+", "", x) in ("Talk", "Implement")]
                        lv = [m for m in (re.fullmatch(r"(\W*)(High|Moderate|Low) threat ([1-5])", x) for x in parts) if m]
                        new = "New signal" in parts
                        need(len(parts) == len(mk) + len(lv) + new and len(mk) <= 1 and len(lv) == 1, "Theme Watch: the meta line of '%s' must be Talk or Implement, the threat, then New signal: %s" % (b.group(1), " | ".join(parts)))
                        if lv:
                            need({"1": "Low", "2": "Low", "3": "Moderate", "4": "High", "5": "High"}[lv[0].group(3)] == lv[0].group(2), "Theme Watch: '%s' is not the level of %s" % (lv[0].group(0), lv[0].group(3)))
                            need(lv[0].group(1).strip() == {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(2)], "Theme Watch: '%s' must show the marker %s for %s" % (lv[0].group(0), {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(2)], lv[0].group(2)))
                        reading, act, since, k = [], "", "", k + 1
                        while k < len(ls):
                            s2 = ls[k].strip()
                            if not s2 or s2 == "<p />":
                                k += 1
                                continue
                            g2 = bgrey(s2)
                            if g2 is not None and g2.startswith("Activity this cycle:"):
                                a_ = bnorm(s2)[len("Activity this cycle:"):].strip()
                                act, _, since = a_.partition(" · Since last cycle: ")
                                k += 1
                                break
                            if g2 is not None or (bold1(s2) and nxt(k) < len(ls) and bgrey(ls[nxt(k)]) is not None):
                                break
                            reading.append(bnorm(s2))
                            k += 1
                        need(not (new and since), "Theme Watch: a new signal shows no Since last cycle")
                        marks_ = ({"Talk": "🗣 Talk · ", "Implement": "🔧 Implement · "}[mk[0]] if mk else "") + ("%s %s %s/5 · " % ({"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(2)], lv[0].group(2), lv[0].group(3)) if lv else "")
                        body_.append([b.group(1).strip(), act.strip(), "New signal" if new else since.strip(), marks_ + " ".join(reading)])
                        j = k
                        continue
                    if g is not None and re.match(r"Quiet this cycle: ", g) and not quiet and not gaps:
                        quiet = [x.strip() for x in re.sub(r"\.$", "", bnorm(s)[len("Quiet this cycle: "):]).split(", ") if x.strip()]
                        body_ += [[x, "Nothing this cycle", "", "⚪ Quiet"] for x in quiet]
                        j += 1
                        continue
                    if g is not None and re.match(r"\W*" + BGAP, g):
                        gaps.append(bnorm(s))
                        j += 1
                        continue
                    break
            row_ = lambda c: "| " + " | ".join(bnorm(x) for x in c) + " |"
            return j, [bnorm(ls[i])] + [row_(c) for c in head_[:1]] + [row_(c) for c in body_] + gaps
        BSTART = [
            ("What users actually say", r"#{2,3} .*\bWhat users (?:actually )?say\b.*", True),
            ("Bets reading", r"#{2,3} .*\bBets reading\b.*", True),
            ("Stories that built", r"\*\*\W*Stories that built\*\*\\?", False),
            ("Who owns whom", r"\*\*Who owns whom\*\*\\?", False),
            ("Theme Watch", r"(?:\*\*[^*]*\bTheme Watch\b[^*]*\*\*|#{2,4} .*\bTheme Watch\b.*)\\?", False),
        ]
        def bread(text, side):
            # The text with each block in its stored form, and each block's stored form by name, in order.
            ls, out, found, i = [], [], [], 0
            for l in text.split("\n"):
                # On Notion a Title-pair may hold the bold title and the block's first line in one paragraph, joined by
                # <br>: what follows the <br> is read as the block's first line.
                br_ = re.match(r"(.*?)<br\s*/?>(.*)", l.strip())
                if br_ and any(re.fullmatch(p_, br_.group(1).strip(), re.I) for n, p_, h in BSTART if n in ("Stories that built", "Who owns whom")):
                    ls += [br_.group(1).strip(), br_.group(2).strip()]
                else:
                    ls.append(l)
            while i < len(ls):
                hit = next(((n, h) for n, p_, h in BSTART if re.fullmatch(p_, ls[i].strip(), re.I)), None)
                if not hit:
                    out.append(ls[i])
                    i += 1
                    continue
                name, heading = hit
                if name == "Theme Watch":
                    j, form = bwatch(ls, i, side)
                else:
                    j = i + 1
                    while j < len(ls):
                        s = ls[j].strip()
                        if re.match(r"#{1,%d} " % (2 if name == "Bets reading" else 6), s) or s == "---" or re.match(r"</?toggle\b", s) or (not heading and bold1(s)):
                            break
                        j += 1
                    seg = ls[i + 1:j]
                    asis = side == "s" or (name == "Bets reading" and any(l.startswith("### ") for l in seg)) or (name in ("Stories that built", "Who owns whom") and any(l.strip().startswith("- **") for l in seg))
                    if asis:
                        form = stored_(seg)
                    elif name == "What users actually say":
                        form = [x for _, x in blines(seg)]
                    elif name == "Bets reading":
                        form = bbets(seg)
                    elif name == "Stories that built":
                        form = bstories(seg)
                    else:
                        form = bowners(seg)
                    form = ([] if heading else [bnorm(ls[i])]) + form
                    if heading:
                        out.append(ls[i])
                found.append((name, form))
                out += [""] + form + [""]
                i = j
            return "\n".join(out), found
        t, sb = bread(t, "s")
        raw, rb = bread(raw, "r")
        bwords = lambda l: " ".join(re.sub(r"[*\\]", " ", l.replace("\ufe0f", "")).split())
        for name in dict.fromkeys(n for n, _ in sb + rb):
            sf, rf = [f for n, f in sb if n == name], [f for n, f in rb if n == name]
            if len(sf) != len(rf):
                need(False, "%s: on %s, the block stands %d times in the source and %d times on the page" % (name, "Notion" if lnotion else "a Claude doc", len(sf), len(rf)))
                continue
            for a_, b_ in zip(sf, rf):
                a_, b_ = [bwords(x) for x in a_], [bwords(x) for x in b_]
                if a_ != b_:
                    at = next((k for k in range(min(len(a_), len(b_))) if a_[k] != b_[k]), min(len(a_), len(b_)))
                    sw, pw = (a_[at] if at < len(a_) else "").split(), (b_[at] if at < len(b_) else "").split()
                    w_ = next((k for k in range(min(len(sw), len(pw))) if sw[k] != pw[k]), min(len(sw), len(pw)))
                    need(False, "%s differs between source and %s, read back into its stored form, at line %d, word %d: source '%s', page '%s'" % (name, "Notion" if lnotion else "the Claude doc", at + 1, w_ + 1, " ".join(sw[max(0, w_ - 4):w_ + 6]) or "none", " ".join(pw[max(0, w_ - 4):w_ + 6]) or "none"))
        PORD = ["Read", "Dated", "Threat", "Talk/Implement", "Story", "Origin", "Certainty", "Sources", "Verdict", "Status"]
        def pparts(x):
            # A profile item's parts in one order, Dated left out: the page draws no Dated part.
            ls, out = x.split("\n"), []
            k = 0
            while k < len(ls):
                run = []
                ispart = lambda l: bool(re.match(r"- (%s): " % "|".join(re.escape(p_) for p_ in PORD), l.strip()))
                while k < len(ls) and ispart(ls[k]):
                    run.append(ls[k].strip())
                    k += 1
                    # Blank lines between an item's parts (the meta line and the source line are paragraphs) are not a break.
                    nb = next((m for m in range(k, len(ls)) if ls[m].strip() and ls[m].strip() != "<p />"), len(ls))
                    if nb < len(ls) and ispart(ls[nb]):
                        k = nb
                if run:
                    out += sorted((r_ for r_ in run if not r_.startswith("- Dated: ")), key=lambda r_: PORD.index(r_[2:].split(":", 1)[0]))
                    continue
                out.append(ls[k])
                k += 1
            return "\n".join(out)
        if profile:
            # A profile's items are drawn per the Item row of the read layer guide: the title as a bold paragraph, the
            # body, one meta line (Talk or Implement, the threat, the story), then one source line (origin and
            # certainty, Read <date>, the links); a reality check item adds its Verdict line. Each section's fixed
            # subtitle is drawn under its title. Where we win and Do not fight here are the green and yellow callouts,
            # holding their title, subtitle and items; a doc export joins a callout into one paragraph. The positioning
            # block is a quote: Positioning, Currently, Previously, then the reading. Each is read back into its parts.
            SUBS = {"What changed since we last looked?", "Do they deliver what they claim?", "What do they say about themselves?", "What can we verify?", "Where are they heading?", "What do they build towards over time?", "Where do we hold the advantage?", "Where are they ahead?", "What we cannot answer yet", "How do we compare?", "What would make them more dangerous?"}
            WIN = {"Where we win": "💚", "Do not fight here": "⚠️"}
            SRCL = r"(?:(Self-declared|Independent(?:, verified)?)\s+)?(?:(?:✅|🟠|◽)\s*(Confirmed|Reported|Inferred)\s+)?Read (\d{4}-\d{2}(?:-\d{2})?|[Uu]ndated)(?:,\s*(.+))?"
            META = r"(?:(?:🗣|🔧)\s*(Talk|Implement))?\s*(?:·\s*)?(?:(?:🔴|🟡|⚪)\s*(High|Moderate|Low) ([1-5])/5)?(?:\s*·\s*(.+))?"
            ls, pre = raw.split("\n"), []
            k = 0
            while k < len(ls):
                s = ls[k].strip()
                co = re.match(r'<callout\b[^>]*\bicon="([^"]*)"', s)
                if co and re.match(r"(💚|⚠)", co.group(1)):
                    # A Notion green or yellow callout: its bold title is the section.
                    k += 1
                    while k < len(ls) and not ls[k].strip():
                        k += 1
                    b = bold1(ls[k]) if k < len(ls) else None
                    if b and b.group(1).strip() in WIN:
                        pre.append("## %s %s" % (WIN[b.group(1).strip()], b.group(1).strip()))
                        k += 1
                    continue
                dc = re.match(r"(💚|⚠)️?\s*\*\*(Where we win|Do not fight here)\*\*\s*(.*)$", s)
                if dc:
                    # A doc callout, its paragraphs joined into one: the title, the italic subtitle, then each item
                    # (its bold title, its body, its source line).
                    pre.append("## %s %s" % (WIN[dc.group(2)], dc.group(2)))
                    rest = dc.group(3)
                    sub_ = re.match(r"\*(?!\*)([^*]+)\*\s*", rest)
                    if sub_:
                        pre.append("*%s*" % sub_.group(1).strip())
                        rest = rest[sub_.end():]
                    bt = list(re.finditer(r"\*\*([^*]+)\*\*", rest))
                    if not bt or rest[:bt[0].start()].strip():
                        pre.append(rest[:bt[0].start() if bt else len(rest)].strip())
                    for n_, mi in enumerate(bt):
                        pre.append("**%s**" % mi.group(1).strip())
                        it = rest[mi.end():bt[n_ + 1].start() if n_ + 1 < len(bt) else len(rest)].strip()
                        ms = re.match(r"(.*?)\s*(" + SRCL + r")$", it)
                        body_, sl = (ms.group(1), ms.group(2)) if ms else (it, "")
                        pre += [x for x in (body_.strip(), sl.strip()) if x]
                    k += 1
                    continue
                if s == "</callout>" and any(re.match(r"## (💚|⚠)", p_) for p_ in pre[-40:]):
                    k += 1
                    continue
                pre.append(ls[k])
                k += 1
            out, sec, fresh, k = [], "", False, 0
            while k < len(pre):
                l = pre[k]
                s = l.strip()
                if s.startswith("## "):
                    sec, fresh = s, True
                    out.append(l)
                    k += 1
                    continue
                if not s or s == "<p />" or s == "---":
                    out.append(l)
                    k += 1
                    continue
                g = bgrey(s)
                if fresh and g is not None and " ".join(g.split()) in SUBS:
                    fresh = False
                    k += 1
                    continue
                fresh = False
                if "Bets reading" in sec or "What they are" in sec:
                    out.append(l)
                    k += 1
                    continue
                if s.startswith(">"):
                    # The positioning block: Positioning, then Currently, Previously, the reading.
                    q = []
                    while k < len(pre) and pre[k].strip().startswith(">"):
                        q.append(re.sub(r"^>\s*", "", pre[k].strip()))
                        k += 1
                    pcs = [bnorm(p_) for p_ in re.split(r"<br\s*/?>|\\\s*(?:\n|$)", "\n".join(q)) for p_ in [p_.strip()] if p_]
                    pcs = [p_ for x in pcs for p_ in x.split("\n") if p_.strip()]
                    if pcs and re.fullmatch(r"\*\*Positioning\*\*", pcs[0]):
                        for p_ in pcs[1:]:
                            mq = re.match(r"(Currently|Previously): (.*)$", p_)
                            out.append("- %s: %s" % ({"Currently": "Quote", "Previously": "Previously"}[mq.group(1)], mq.group(2)) if mq else "- Reading: " + p_)
                    else:
                        out += ["> " + x for x in q]
                    continue
                x = bnorm(s)
                b = bold1(s)
                if b and g is None:
                    out.append("### " + b.group(1).strip())
                    k += 1
                    continue
                mm = re.fullmatch(META, x)
                if mm and (mm.group(1) or mm.group(2)):
                    out += (["- Threat: %s %s/5" % (mm.group(2), mm.group(3))] if mm.group(2) else []) + (["- Talk/Implement: " + mm.group(1)] if mm.group(1) else []) + (["- Story: " + mm.group(4).strip()] if mm.group(4) else [])
                    k += 1
                    continue
                ms = re.fullmatch(SRCL, x)
                if ms:
                    out += ["- Read: " + ms.group(3)] + (["- Origin: " + ms.group(1)] if ms.group(1) else []) + (["- Certainty: " + ms.group(2)] if ms.group(2) else []) + (["- Sources: " + ms.group(4).strip()] if ms.group(4) else [])
                    k += 1
                    continue
                mv = re.fullmatch(r"Verdict: (.+)", x)
                if mv:
                    out.append("- Verdict: " + mv.group(1))
                    k += 1
                    continue
                out.append(l)
                k += 1
            raw = "\n".join(out)
            t, raw = pparts(t), pparts(raw)
        # Every word of the stored edition or profile, in order, is on the page, and the page holds no other word: a
        # dropped or changed line, callout, quote, score or tag fails. Compared as lowercase words (accented letters
        # kept), numbers and the signs % € $ £ + and minus (a hyphen counts only before a number, so list marks and
        # rules do not), after the blocks and items are read back; the page title (a page property on Notion, the
        # doc's own title) is left out, and so are link addresses, compared below.
        def wstream(x):
            x = re.sub(r"(?m)^# [^\n]*$", "", html.unescape(x)).replace("’", "'").replace("‘", "'")
            x = re.sub(r"\[([^\]]*)\]\([^)\s]*\)", r"\1", x)
            return re.findall(r"[^\W_]+(?:'[^\W_]+)?|[%€$£+−]|(?<![\w-])-(?=[\d€$£])", re.sub(r"<[^>]+>", " ", x).lower())
        ws, wr = wstream(t), wstream(raw)
        if ws != wr:
            at = next((k for k in range(min(len(ws), len(wr))) if ws[k] != wr[k]), min(len(ws), len(wr)))
            need(False, "words differ between source and %s, at word %d: source '%s', page '%s'" % ("Notion" if lnotion else "the Claude doc", at + 1, " ".join(ws[max(0, at - 5):at + 8]) or "none", " ".join(wr[max(0, at - 5):at + 8]) or "none"))
        mdl = lambda x: re.findall(r"\]\((https?://[^)\s]+)\)", x)
        need(mdl(t) == mdl(raw), "link targets differ between source and %s" % ("Notion" if lnotion else "the Claude doc"))
    raw_full, body = raw, re.sub(r"(?is)<(script|style)\b.*?</\1>", "", raw)
    r = undrawn(plain(raw)) if profile else plain(raw)
    noemoji = lambda x: re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", "", x) if kit else x
    heads = lambda x: [" ".join(noemoji(h).replace("**", "").split()) for h in re.findall(r"^#{2,3} +(.+)$", x, re.M)]
    # A mark and its threat are compared as one score. A lone mark (an entry with no threat score) is its own line,
    # "🗣️ Talk" in the source and the word alone in a kit page's meta line: compared too, so a page that drops or
    # flips it fails.
    scores = lambda x: [("Mark: " + m.group(1)) if m.group(1) else m.group(0) for m in re.finditer(r"(?:🗣️|🔧)[^\n·]*·\s*(?:🔴|🟡|⚪)[^\n]*?\d/5|(?m:^[ \t]*(?:(?:🗣️|🔧)[ \t]*)?(Talk|Implement)[ \t]*$)", x)]
    if kit and profile:
        # A stored profile point keeps its marks as parts (- Threat: High 4/5, - Talk/Implement: Implement); the page draws them as one meta line.
        # A claim's row shows only its Talk or Implement (the claims table of docs/design-system.md), so a claim is compared on that mark.
        def pscores(x):
            out, claims = [], False
            for blk in re.split(r"(?m)^(?=#{2,3} )", x):
                if blk.startswith("## "):
                    claims = "What they claim" in blk.split("\n", 1)[0]
                th = re.search(r"(?m)^- Threat: (High|Moderate|Low) (\d)/5", blk)
                ti = re.search(r"(?m)^- Talk/Implement: (Talk|Implement)", blk)
                vd = re.search(r"(?m)^- Verdict: (.+)$", blk)
                if vd:
                    out.append("Verdict: " + vnorm(vd.group(1)))
                # The old form: a quote block that opens with the bold verdict line, drawn as written.
                out += ["Verdict: " + v.strip() for v in re.findall(r"(?m)^>\s*\*\*Verdict: (.+?)\*\*\s*$", blk)]
                if claims and ti and blk.startswith("### "):
                    out.append("Claim mark: " + ti.group(1))
                elif ti and not th and blk.startswith("### "):
                    out.append("Mark: " + ti.group(1))
                elif th and not ti and blk.startswith("### "):
                    out.append("Threat: %s %s/5" % (th.group(1), th.group(2)))
                elif th and ti:
                    out.append("%s %s · %s %s %s/5" % ({"Talk": "🗣️", "Implement": "🔧"}[ti.group(1)], ti.group(1), {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[th.group(1)], th.group(1), th.group(2)))
            return out
        scores = lambda x, _s=scores: pscores(x) if x is t else re.findall(r"(?:🗣️|🔧)[^\n·]*·\s*(?:🔴|🟡|⚪)[^\n]*?\d/5|(?:Claim mark|Mark): (?:Talk|Implement)|Threat: (?:High|Moderate|Low) \d/5|Verdict: [^\n]+", x)
    for i, line in enumerate(r.splitlines(), 1):
        need(chr(8212) not in line, f"rendered: em dash on line {i}")
    need(heads(t) == heads(r), f"section headings differ: source {heads(t)} vs rendered {heads(r)}")
    # A line is compared as the reader sees it: a link as its text, a chip without its backticks. So a page that draws
    # the stored line faithfully passes, and the stored line is never edited to pass (operating-rules.md §11).
    drawn = lambda l: re.sub(r"`([^`\n]*)`", r"\1", re.sub(r"\[([^\]\n]*)\]\([^)\s]*\)", r"\1", l))
    legends = lambda x: [" ".join(noemoji(re.sub(r"^\s*(?:>\s*)?(?:\d+\.\s+|[-*]\s+)?", "", drawn(l))).replace("*", "").replace("\\" if kit else "*", "").strip(" _").split()) for l in x.splitlines() if " · " in l and not re.search(r"\d/5", l)
                         and not (kit and re.search(r"^\s*\||\]\(|`|\b(?:Self-declared|Independent)\b", l))]
    # On a kit page a table row, and a sources line (links, chips, origin words), are compared as a row or as reader
    # text, not here.
    need(legends(t) == legends(r), "legend lines differ between source and rendered")
    if not re.search(r"(?i)<a\s[^>]*\bhref=", raw_full):
        # A Markdown render keeps its links as written: since a line is compared by its link text, its link
        # targets are compared too, in order, so a changed or dropped address still fails.
        ltargets = lambda x: [u for l in x.splitlines() if " · " in l and not re.search(r"\d/5", l)
                              and not (kit and re.search(r"^\s*\||\]\(|`|\b(?:Self-declared|Independent)\b", l))
                              for u in re.findall(r"\]\(([^)\s]*)\)", l)]
        need(ltargets(t) == ltargets(r), "link targets differ on a legend or source line between source and rendered")
    need([" ".join(x.split()) for x in scores(t)] == [" ".join(x.split()) for x in scores(r)], "scores or their order differ between source and rendered" + (f": source {scores(t)} vs rendered {scores(r)}" if kit else ""))
    marks = lambda x: re.findall(r"✏|🚩|✅|💚|⚠|(?:So what|What's) for us", x.replace("\ufe0f", ""))
    need(marks(t) == marks(r), f"callouts differ between source and rendered: source {marks(t)} vs rendered {marks(r)}")
    if kit and profile:
        # Each point's origin and certainty are drawn as words in its source line: compared in order, one pair per point.
        sp = []
        for blk in re.split(r"(?m)^(?=#{2,3} |- Quote: )", undrawn(t)):
            o = re.search(r"(?m)^- Origin: (.+)$", blk)
            c = re.search(r"(?m)^- Certainty: (Confirmed|Reported|Inferred)\b", blk)
            if c:
                sp.append(((o.group(1).strip() if o else ""), c.group(1)))
        pp = []
        for chunk in re.split(r"(?i)<article\b|<h3>", raw):
            seen = []
            for o, c in re.findall(r"(?is)<span>\s*([^<>]*?)(?:&nbsp;|\s)*<span class=\"tip\"[^>]*>\s*<u>(Confirmed|Reported|Inferred)</u>", chunk):
                pr = (" ".join(html.unescape(o).split()), c)
                if pr not in seen:
                    seen.append(pr)
            pp += seen
        need(sp == pp, f"origin or certainty differs between source and rendered: source {sp} vs rendered {pp}")
    if kit:
        # Reader text: every title, sentence and source name of the stored source must be on the page, in order.
        # Compared as lowercase words (numbers and the symbols % € $ £ + kept), with month names read as their
        # three letters, so case, emphasis, emoji and punctuation drawn differently do not count. A sentence must
        # be one unbroken run of words on the page. A source line (origin, certainty, source names and dates) may
        # have tooltip words between its words, as the page draws it, but no more than a few.
        # Not compared this way: the opening line's date span (redrawn from the run's dates), the legend, the stamp,
        # tables (compared as rows) and a profile's mark lines (Read, Dated, Talk/Implement, Threat, Origin,
        # Certainty, Verdict, Status), which the checks above compare.
        MONTHS = "january february march april may june july august september october november december".split()
        def toks(x):
            x = html.unescape(x).replace("’", "'").replace("‘", "'")
            x = re.sub(r"\b(%s)[a-z]*\.? (\d{1,2}),? (\d{4})\b" % "|".join(m[:3] for m in MONTHS), r"\2 \1 \3", x, flags=re.I)
            x = re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", lambda m: "%d %s %s" % (int(m.group(3)), MONTHS[int(m.group(2)) - 1], m.group(1)) if 0 < int(m.group(2)) < 13 else m.group(0), x)
            x = re.sub(r"\b(\d{4})-(\d{2})\b", lambda m: "%s %s" % (MONTHS[int(m.group(2)) - 1], m.group(1)) if 0 < int(m.group(2)) < 13 else m.group(0), x)
            w = re.findall(r"[a-z0-9]+(?:'[a-z]+)?|[%€$£+]", x.lower())
            return [t[:3] if t in MONTHS else t for t in w]
        def drop(x, cls):
            # Removes each element whose class list holds cls, with all it holds.
            out = ""
            while True:
                m = re.search(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?' + cls + r'(?:\s[^"]*)?"[^>]*>', x)
                if not m:
                    return out + x
                tag, depth, k = m.group(1), 1, m.end()
                for e in re.finditer(r"<(/?)" + tag + r"\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        k = m.end() + e.end()
                        break
                out, x = out + x[:m.start()], x[k:]
        def inner(x, cls):
            # The text of each element whose class list holds cls.
            out = []
            for m in re.finditer(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?' + cls + r'(?:\s[^"]*)?"[^>]*>', x):
                depth, k = 1, len(x)
                for e in re.finditer(r"<(/?)" + m.group(1) + r"\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        k = m.end() + e.end()
                        break
                out.append(x[m.end():k])
            return out
        pg = re.sub(r"(?is)<(script|style|svg)\b.*?</\1>|<aside\b.*?</aside>|<footer\b.*?</footer>", " ", kit_page)
        pg = drop(pg, "rail")
        # One word list for the page with its tooltips (ftoks), and the same without them (ptoks), with where each
        # ptoks word sits in ftoks, so a source is tied to the text around it.
        ftoks, ptoks, pmap = [], [], []
        def split_pops(x):
            # The page cut into text and tooltips, alternating, each tooltip whole even when it holds other spans.
            out = []
            while True:
                m = re.search(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?pop(?:\s[^"]*)?"[^>]*>', x)
                if not m:
                    return out + [x]
                tag, depth, k = m.group(1), 1, len(x)
                for e in re.finditer(r"<(/?)" + tag + r"\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        k = m.end() + e.end()
                        break
                out += [x[:m.start()], x[m.start():k]]
                x = x[k:]
        for k, seg in enumerate(split_pops(pg)):
            w = toks(re.sub(r"<[^>]+>", " ", seg))
            if k % 2 == 0:
                pmap += range(len(ftoks), len(ftoks) + len(w))
                ptoks += w
            ftoks += w
        inv = lambda f: next((i for i, j in enumerate(pmap) if j >= f), len(pmap))
        # The reader's own words: the page without tooltips and without what the page draws itself (section titles
        # and subtitles, meta and source lines, labels, the facts list). Every word left must come from the source.
        rd = drop(pg, "pop")
        for cls in ("eyebrow", "sub", "meta", "src", "back", "key", "cp", "t52", "sys"):
            rd = drop(rd, cls)
        for cls in ("v3w", "v3s"):
            rd = drop(rd, cls)
        # An empty section's own grey line (design-system.md, Content kinds, Empty section) is the page's words, not the file's.
        rd = re.sub(r'(?is)<p class="gl">(?:\s*<svg\b.*?</svg>)?\s*Nothing to report this time\.?\s*</p>', " ", rd)
        # Compact rows (L2: Other competitors, Who owns whom) are reader text, cell by cell: every word must come from the source.
        rd = re.sub(r'(?is)<table class="tb cmp">(.*?)</table>', lambda m: "".join("<p>%s</p>" % " ".join(re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r_)) for r_ in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", m.group(1))), rd)
        rd = re.sub(r'(?is)<section\b[^>]*id="[^"]*--stories"[^>]*>.*?</section>|<table\b.*?</table>', " ", rd)
        # "Their own description." and "Before:" are a profile's own words over its self-description; an edition's quote
        # line holds only who said it and when.
        rd = re.sub(r'(?is)<p class="qn">(.*?)</p>', lambda m: "<p>" + (re.sub(r"Their own description\.|Before:", " ", m.group(1)) if profile else m.group(1)) + "</p>", rd)
        rd = re.sub(r"(?is)<details\b.*?</details>|<dl\b.*?</dl>|<button\b.*?</button>|<b>(?:What's for us|Decided|Open decision)</b>", " ", rd)
        rd = re.sub(r'(?is)(<div class="fu (?:win|nof)[^"]*">\s*)<b>.*?</b>', r"\1", rd)
        rtoks, rcov = toks(re.sub(r"<[^>]+>", " ", rd)), set()
        # The opening line is drawn above the first section: its words cover only text there.
        top_n = len(toks(re.sub(r"<[^>]+>", " ", rd.split('<section class="sec"', 1)[0])))
        src, isprof = kit_src, kit_src.startswith("---\n")
        if isprof:
            src = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S)
            src = oldasides(undrawn(src))
            # What they are is drawn at the top of the view, wherever the profile stores it (checked above): its
            # lines are read there, first, so a profile storing it below another section still reads in order.
            wta_ = re.search(r"(?ms)^## [^\n]*What they are[^\n]*\n(.*?)(?=^## |\Z)", src)
            if wta_ and src[:wta_.start()].strip():
                src = wta_.group(1) + "\n" + src[:wta_.start()] + src[wta_.end():]
        h1 = list(re.finditer(r"(?m)^# .*(?:Digest|Flash Report|Monthly|Reality check).*$", src))
        if h1:
            src = src[h1[-1].end():]
        def find_run(st, stream, at):
            # The first unbroken run of st in stream at or after at; -1 when none.
            return next((i for i in range(at, len(stream) - len(st) + 1) if stream[i:i + len(st)] == st), -1)
        def loose(st, stream, at, gap=12):
            # st in order in stream from at, with at most gap other words between two of its words; end or -1.
            for i in range(at, len(stream)):
                if stream[i] != st[0]:
                    continue
                k, ok = i, True
                for w in st[1:]:
                    nxt = next((j for j in range(k + 1, min(len(stream), k + 2 + gap)) if stream[j] == w), -1)
                    if nxt < 0:
                        ok = False
                        break
                    k = nxt
                if ok:
                    return k + 1
            return -1
        SKIP = ("Read", "Dated", "Threat", "Talk/Implement", "Origin", "Certainty", "Verdict", "Status", "Story", "Evidence", "Distance", "Sharpest")
        # An item's parts: a list line that starts with another word and a colon ("- Where they are close: ...") is reader text.
        PARTS = r"(?:%s)" % "|".join(re.escape(k) for k in SKIP + ("Sources", "Note", "Quote", "Previously", "Reading", "Question"))
        # A point's story is drawn in its meta line, before its text: story names are compared as their own list.
        if isprof:
            sst = [" ".join(toks(v)) for v in re.findall(r"(?m)^- Story: (.+)$", src)]
            pst = [" ".join(toks(re.sub(r"<[^>]+>", " ", v))) for v in re.findall(r'(?is)<span class="sn"[^>]*>(.*?)</span>', kit_page)]
            need(sst == pst, f"story names differ between source and rendered: source {sst} vs rendered {pst}")
            # A bet's tags (its evidence classes, then its distance) are its meta line, in order.
            bets = re.search(r"(?ms)^## [^\n]*Bets reading[^\n]*\n(.*?)(?=^## |\Z)", src)
            stg = []
            for blk in re.split(r"(?m)^(?=### )", bets.group(1) if bets else "")[1:]:
                ev = re.search(r"(?m)^- Evidence: (.+)$", blk)
                ds = re.search(r"(?m)^- Distance: (.+)$", blk)
                stg.append([x.strip() for x in (ev.group(1).split(",") if ev else [])] + ([ds.group(1).strip()] if ds else []))
            ptg = [[" ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split()) for x in re.findall(r"(?is)<span\b[^>]*>(.*?)</span>", mm.group(1))]
                   for mm in re.finditer(r'(?is)<article class="it bet">.*?<div class="meta mw">(.*?)</div>', kit_page)]
            need(stg == ptg, f"Bets reading tags differ between source and rendered: source {stg} vs rendered {ptg}")
        pos, fpos, missing, opening = 0, 0, [], True
        pend = {}
        for l in src.splitlines():
            x = l.strip().replace("\\[", "[").replace("\\]", "]")
            if x.startswith("## "):
                opening = False
            if x.startswith("#"):
                pend = {}
            if not x or x.startswith(("#", "|")) or x == "---":
                continue
            part = re.match(r"^- (%s): (.*)$" % PARTS, x) if isprof else None
            if part and part.group(1) in ("Origin", "Certainty", "Dated"):
                pend[part.group(1)] = part.group(2)
            if part and part.group(1) in SKIP:
                continue
            if part and part.group(1) == "Sources":
                # A point's source line shows its origin, certainty, source names and date together.
                x = "- Sources: " + " ".join(pend.get(k, "") for k in ("Origin", "Certainty")) + " " + part.group(2) + " " + re.sub(r"(?i)^undated$", "", pend.get("Dated", "").strip())
                part = re.match(r"^- ([\w/ -]+): (.*)$", x)
            issrc = bool(part and part.group(1) == "Sources") or bool(re.match(r"^\*?\[(?:Self-declared|Independent)|^\*?(?:✅|🟠|◽)", x))
            x = part.group(2) if part else x
            x = re.sub(r"^>\s*(?:\*\*What's for us\.\*\*\s*)?", "", x)
            x = re.sub(r"^(?:\d+\.|[-*])\s+(?:(?:Quote|Question):\s*)?", "", x)
            x = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x)
            if opening:
                x = re.sub(r"(?:^|(?<=[.*]\s))\*?(?:Covering|Covers) [^.]*\.\s*", "", x)
                x = re.sub(r"\*?(?:Not covered:[^.]*|Anything from [^.]* not covered yet)\.\s*", "", x)
                # The opening legend, in either written form, is stood in for by the page's own key (side rail).
                if re.match(r"^\*?(?:Legend:|🗣️ Talk:)", x) or islegend(x):
                    continue
            if re.match(r"^[*_]?(?:Created )?(?:\d{1,2} [A-Z][a-z]+|[A-Z][a-z]+ \d{1,2},) \d{4} · v[\d.]+(?: · [^\n]*)?[*_]?$", x):
                continue
            x = re.sub(r"(?:🗣️|🔧)\s*(?:Talk|Implement)\s*·\s*(?:🔴|🟡|⚪)\s*(?:High|Moderate|Low)\s*\d/5\.?", "", x)
            # A mark alone, the marker line of an entry holding only corporate events, is drawn by the page's own mark.
            x = re.sub(r"^(?:🗣️|🔧)\s*(?:Talk|Implement)$", "", x)
            # A source written at the end of a line is compared as a source line.
            cut = re.search(r" \[(?:Self-declared|Independent)", x)
            head_, tail = (x[:cut.start()], x[cut.start() + 1:]) if cut else (x, "")
            if tail:
                x, srcs = head_, [tail]
            else:
                srcs = []
            if issrc:
                x, srcs = "", ([head_] + srcs if tail else [x])
            for sent in re.split(r"(?<=[.!?])\s+", x):
                st = toks(sent)
                if not st:
                    continue
                hit = find_run(st, ptoks, pos)
                if hit < 0:
                    missing.append(" ".join(sent.split())[:80])
                else:
                    pos = hit + len(st)
                    fpos = max(fpos, pmap[pos - 1] + 1)
            for sl in srcs:
                st = toks(re.sub(r"\bverified\b", "confirmed", sl))
                stop = loose(st, ftoks, fpos) if st else fpos
                if stop < 0:
                    missing.append(" ".join(sl.split())[:80])
                else:
                    fpos = stop
                    pos = max(pos, inv(stop))
        need(not missing, "reader text missing or changed on the page, or out of order: " + " | ".join(missing[:5]))
        # Which of the reader's words the source holds: every line of the source, cut at its commas and full stops,
        # each part marking the first place on the page that holds it and is not marked yet.
        # Only reader lines count here: section titles, the legend, the stamp, the opening line's date span, mark
        # parts and source lines are drawn in the page's own parts, so their words cannot cover reader text.
        srcbag, notebag, opening = {"confirmed", "reported", "inferred", "self", "declared", "independent"}, set(), True
        for l in src.splitlines():
            x = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l.strip().replace("\\[", "[").replace("\\]", "]"))
            if x.startswith("## "):
                opening = False
            if re.match(r"^#{1,2} ", x) or x == "---":
                continue
            part = re.match(r"^- (%s): " % PARTS, x) if isprof else None
            if (part and part.group(1) in SKIP + ("Sources",)) or re.match(r"^\*?(?:\[(?:Self-declared|Independent)|✅|🟠|◽|Legend:|🗣️ Talk:)", x) \
                    or re.match(r"^[*_]?(?:Created )?(?:\d{1,2} [A-Z][a-z]+|[A-Z][a-z]+ \d{1,2},) \d{4} · v[\d.]+", x):
                srcbag.update(toks(re.sub(r"\bverified\b", "confirmed", x)))
                continue
            cut = re.search(r" \[(?:Self-declared|Independent)", x)
            if cut:
                srcbag.update(toks(re.sub(r"\bverified\b", "confirmed", x[cut.start():])))
                x = x[:cut.start()]
            if opening:
                x = re.sub(r"(?:^|(?<=[.*]\s))\*?(?:Covering|Covers) [^.]*\.\s*", "", x)
            x = re.sub(r"(?:🗣️|🔧)\s*(?:Talk|Implement)\s*·\s*(?:🔴|🟡|⚪)\s*(?:High|Moderate|Low)\s*\d/5\.?", "", x)
            # A mark alone, the marker line of an entry holding only corporate events, is drawn by the page's own mark.
            x = re.sub(r"^(?:🗣️|🔧)\s*(?:Talk|Implement)$", "", x)
            x = re.sub(r"^(?:#+|>|(?:\d+\.|[-*])\s+(?:%s:\s)?)\s*" % PARTS, "", x)
            x = re.sub(r"[*_`\\]", "", x)
            if part and part.group(1) == "Note":
                notebag.update(toks(x))
            # A date written "October 5, 2026" is one phrase: its comma does not cut it.
            x = re.sub(r"\b(%s)[a-z]*\.? (\d{1,2}), (\d{4})\b" % "|".join(m[:3].capitalize() for m in MONTHS), r"\2 \1 \3", x)
            for phrase in re.split(r"(?<=[.!?;:,])\s+|\s·\s", x):
                st = toks(phrase)
                if not st:
                    continue
                # The first place holding the part that is not yet marked.
                rh = 0
                while True:
                    rh = find_run(st, rtoks, rh)
                    if rh < 0 or not all(i in rcov for i in range(rh, rh + len(st))):
                        break
                    rh += 1
                if rh >= 0 and opening and not isprof and rh + len(st) > top_n:
                    rh = -1
                if rh >= 0:
                    rcov.update(range(rh, rh + len(st)))
        extra, run_ = [], []
        for i, w in enumerate(rtoks + [None]):
            if w is not None and i not in rcov:
                run_.append(w)
            elif run_:
                extra.append(" ".join(run_)[:80])
                run_ = []
        need(not extra, "reader text on the page that the source does not hold: " + " | ".join(extra[:5]))
        # The page's own parts hold only their own kind of words: no sentence can hide in them.
        nopop = re.sub(r'(?is)<section\b[^>]*id="[^"]*--stories"[^>]*>.*?</section>|<table\b.*?</table>', " ", drop(pg, "pop"))
        plainw = lambda h: toks(re.sub(r"<[^>]+>", " ", h))
        nums = lambda w: w.isdigit() or w in [m[:3] for m in MONTHS]
        sneak = []
        for h in inner(nopop, "meta"):
            sneak += [w for w in plainw(drop(h, "sn")) if not (nums(w) or w in srcbag or w in ("talk", "implement", "high", "moderate", "low", "threat"))]
        for h in inner(nopop, "v3w"):
            sneak += [w for w in plainw(h) if w not in ("talk", "implement")]
        for h in inner(nopop, "src") + re.findall(r"(?is)<details\b.*?</details>", nopop):
            sneak += [w for w in plainw(h) if not (nums(w) or w in srcbag or w in notebag or w in ("read", "dated", "details"))]
        for h in re.findall(r'(?is)<article\b.*?</article>', nopop):
            for e in inner(h, "eyebrow"):
                sneak += [w for w in plainw(e) if w not in ("sales", "point", "content", "angle", "product", "signal", "our", "reading")]
        if isprof:
            fbag = set(toks(" ".join(v for _, v in fields))) | {"yes", "no", "why", "direct", "adjacent", "partners", "and", "influencers", "emerging", "niche", "alternatives"}
            for h in re.findall(r"(?is)<dd\b.*?</dd>", nopop):
                sneak += [w for w in plainw(h) if not (nums(w) or w in fbag)]
        need(not sneak, "words in the page's own parts (meta, source, details, labels, facts) that the source does not hold: " + " ".join(sneak[:12]))
    # Shape: every table row, in order, compared as plain words, on every output.
    def words(s):
        s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
        return " ".join(re.sub(r"[|*]", " ", s.replace("`", "")).split())
    rows = lambda x: [words(l) for l in x.splitlines() if l.strip().startswith("|") and not re.fullmatch(r"[\s|:-]+", l)]
    if kit:
        # A kit table draws the Talk and Implement marks as icons with their word, and a threat as a dot: each table's
        # body rows are compared cell by cell, in order, Talk and Implement emoji left out and a dot read as its emoji.
        # When the page joins cells (L5 puts the date or name and the text in one cell), the row is compared as one run.
        # A header row is the stored one or the kit's own (templates/page-kit/snippets.html). A stored table the page
        # draws as items instead (the flash strategy brief, design-system.md reuse map) is one item per row: the first
        # cell is its title and the item holds the row's cells and nothing else, in order.
        unmark = lambda x: re.sub(r"\s+([,.;:])", r"\1", " ".join(re.sub(r"(?:🗣|🔧)\ufe0f?\s*", "", x).replace("\ufe0f", "").split()))
        # The only kit header a stored table can be drawn under is the claims table's (L5, class clm); its right column
        # is Talk or Implement. The other kit tables (L1, L3, L4) draw no stored table that parity compares.
        L5TH = ["what they say", "talk or implement"]
        def tables(x):
            out, cur, hd = [], [], None
            lines = x.splitlines() + [""]
            for n, l in enumerate(lines):
                if l.strip().startswith("|"):
                    if re.fullmatch(r"\s*\|[\s|:-]+", l):
                        continue
                    if n + 1 < len(lines) and re.fullmatch(r"\s*\|[\s|:-]+", lines[n + 1]):
                        hd = l
                    else:
                        cur.append(l)
                elif cur or hd:
                    out.append((hd, cur))
                    cur, hd = [], None
            return out
        scells = lambda l: [unmark(words(c)) for c in l.strip().strip("|").split("|")]
        dots = lambda h: re.sub(r'<i\b[^>]*class="dot (h|m|l)"[^>]*>\s*</i>', lambda m: {"h": "🔴", "m": "🟡", "l": "⚪"}[m.group(1)], h)
        pcells = lambda tr, tag="td": [unmark(words(html.unescape(re.sub(r"<[^>]+>", " ", dots(c))))) for c in re.findall(r"(?is)<t[dh]\b[^>]*>(.*?)</t[dh]>", tr)]
        stabs = tables(undrawn(t) if profile else t)
        ptabs = []
        for tb in re.findall(r"(?is)<table\b.*?</table>", raw):
            th = re.search(r"(?is)<thead\b.*?</thead>", tb)
            body_ = re.sub(r"(?is)<thead\b.*?</thead>", "", tb)
            clm_ = bool(re.match(r'(?is)<table\b[^>]*class="[^"]*\bclm\b', tb))
            ptabs.append((pcells(th.group(0)) if th else None, [c for c in (pcells(tr) for tr in re.findall(r"(?is)<tr\b.*?</tr>", body_)) if any(c)], clm_))
        arts = []
        for art in re.findall(r"(?is)<article\b.*?</article>", re.sub(r"(?is)<button\b.*?</button>", "", raw)):
            ti_ = re.search(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art)
            arts.append((unmark(words(html.unescape(re.sub(r"<[^>]+>", " ", ti_.group(1))))) if ti_ else "", unmark(words(html.unescape(re.sub(r"<[^>]+>", " ", art))))))
        def same_row(sc, pc, clm=False):
            # Equal cells; or, in a claims table (L5), its one join: the date or name and the text in the first cell.
            if len(sc) == len(pc):
                return sc == pc
            if not clm:
                return False
            d = len(sc) - len(pc)
            return d > 0 and bool(pc) and pc[0] == " ".join(x for x in sc[:d + 1] if x) and pc[1:] == sc[d + 1:]
        k, ai = 0, 0
        for hd, st in stabs:
            srows = [scells(l) for l in st]
            if k < len(ptabs) and len(ptabs[k][1]) == len(srows) and all(same_row(a_, b_, ptabs[k][2]) for a_, b_ in zip(srows, ptabs[k][1])):
                ph, prow, clm_ = ptabs[k]
                width = len(prow[0]) if prow else len(scells(hd) if hd else [])
                kit5 = clm_ and ph is not None and [c.lower() for c in ph] == L5TH and bool(prow) and all(r_ and r_[-1] in ("Talk", "Implement") for r_ in prow)
                need((hd is None and ph is None) or (ph is not None and len(ph) == width and ((hd is not None and scells(hd) == ph) or kit5)),
                     "table header differs between source and rendered: %s" % " | ".join(ph or ["none"])[:80])
                k += 1
                continue
            # Drawn as items: one item per row, titled by its first cell, holding the row and nothing else.
            need(bool(srows), "table rows differ between source and rendered: a stored table missing from the page: %s" % (hd or "")[:60])
            for sc in srows:
                f = next((n for n in range(ai, len(arts)) if arts[n][0] == sc[0]), -1)
                if f < 0 or arts[f][1] != " ".join(c for c in sc if c):
                    need(False, "table rows differ between source and rendered: %s" % " | ".join(sc)[:60])
                    break
                ai = f + 1
        need(k == len(ptabs), "table rows differ between source and rendered: a table on the page that the source does not hold, or whose rows were dropped or changed")
    else:
        need(rows(t) == rows(r), "table rows differ between source and rendered")
    if kit and not profile:
        # Every source link of the stored edition opens the same address on the page, in order (a competitor name's link
        # to its profile is the page's own).
        # Every address counts, whatever its form (an anchor on the page itself or a placeholder aside), and the page is
        # read as drawn, before any block is read back.
        elinks = lambda x: re.findall(r'\]\(([^)\s#\[][^)\s]*)\)', x)
        pg = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", view_page)
        plinks = [h for h in re.findall(r'(?is)<a\b(?![^>]*class="cn")[^>]*\bhref\s*=\s*["\']?([^"\'\s>]+)', pg) if not h.startswith(("#", "["))]
        sl = elinks(kit_src)
        if sl != plinks:
            at = next((i for i in range(min(len(sl), len(plinks))) if sl[i] != plinks[i]), min(len(sl), len(plinks)))
            need(False, "link targets differ between source and rendered, at link %d: source %s, page %s" % (at + 1, sl[at] if at < len(sl) else "none", plinks[at] if at < len(plinks) else "none"))
        # A competitor name links to its profile: one profiles page address, with the competitor's anchor.
        cnl = re.findall(r'<a\b(?=[^>]*class="cn")[^>]*href="([^"]*)"', view_page)
        bases = {h.split("#")[0] for h in cnl if "#" in h}
        # And to its own anchor: the anchor is the name, lower case, words joined by hyphens.
        slug = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
        for h_, nm_ in re.findall(r'(?is)<a\b(?=[^>]*class="cn")[^>]*href="[^"#]*#([^"]*)"[^>]*>(.*?)</a>', view_page):
            need(h_ == slug(txt(nm_)), "the name '%s' links to the anchor #%s, not its own (#%s)" % (txt(nm_), h_, slug(txt(nm_))))
        own = lambda b: b in ("", "[profiles page address]", "[stories page address]") or b.startswith("https://claude.ai/")
        need(all("#" in h and h.split("#", 1)[1] for h in cnl) and len(bases) <= 2 and all(own(b) for b in bases), "a competitor or story name links somewhere other than one profiles or stories page anchor: %s" % " | ".join(sorted(set(h for h in cnl if "#" not in h)) or sorted(bases))[:120])
    if profile:
        # And the Open questions block.
        need(("Open questions" in t) == ("Open questions" in r), "Open questions present on one side only")
        links = lambda x: re.findall(r'\]\(([^)\s#\[][^)\s]*)\)|<a\b[^>]*\bhref\s*=\s*["\']?([^"\'\s>#\[][^"\'\s>]*)', x)
        need([u or h for u, h in links(t)] == [u or h for u, h in links(body)], "link targets differ between source and rendered")
        need(header or rfields or a.fields, "profile fields not checked: a Claude page needs its <header>, a File export its frontmatter, and a Notion page --fields with its properties")
        if rfields:
            src, out = dict(fields), dict(rfields)
            need(set(src) == set(out), f"field names differ between source and export: {sorted(set(src) ^ set(out))}")
            for k in src:
                need(words(src[k].strip().strip('"')) == words(out.get(k, "").strip().strip('"')), f"field {k} differs between source and export")
        if a.fields:
            import json
            props = json.load(open(a.fields, encoding="utf-8"))
            names = {"name": "Name", "threat_score": "Threat score", "group": "Group", "category": "Category", "ai_native": "AI-native", "evidence_sources": "Evidence sources", "talk_implement": "Talk/Implement", "group_rationale": "Group rationale", "website": "Website", "linkedin": "LinkedIn", "last_updated": "date:Last updated:start", "latest_signal_on": "date:Latest signal on:start", "latest_signal": "Latest signal", "latest_signal_graded": "Latest signal graded"}
            OLDPROP = {"Group": "Tier", "Group rationale": "Tier rationale", "date:Latest signal on:start": "date:Latest move on:start", "Latest signal": "Latest move", "Latest signal graded": "Latest move graded"}
            bare = lambda s: words(re.sub(r"[^\w\s:/.,;'()-]", "", str(s or "")).strip().strip('"'))
            for k, v in fields:
                if k in names:
                    got = props.get(names[k], props.get(OLDPROP.get(names[k], ""), ""))
                    # Threat score is a select drawn as its marker, level and number ("🔴 High 4"): the number is the
                    # stored score, the level must be the score's own, and the marker the level's own (🔴 High,
                    # 🟡 Moderate, ⚪ Low), as Theme Watch requires.
                    ts_ = re.fullmatch(r"(\W*?)\s*(High|Moderate|Low)\s+([1-5])", str(got).strip()) if k == "threat_score" else None
                    if ts_:
                        need(ts_.group(3) == bare(v) and ts_.group(2) == {"1": "Low", "2": "Low", "3": "Moderate", "4": "High", "5": "High"}[ts_.group(3)], f"Notion property {names[k]} differs from the profile field {k}: {got!r} vs {v.strip()!r}")
                        need(ts_.group(1).replace("\ufe0f", "").strip() == {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[ts_.group(2)], f"Notion property {names[k]} '{got}' must show the marker {({'High': '🔴', 'Moderate': '🟡', 'Low': '⚪'})[ts_.group(2)]} for {ts_.group(2)}")
                        continue
                    need(bare(v) == bare(got), f"Notion property {names[k]} differs from the profile field {k}: {got!r} vs {v.strip()!r}")
        if header:
            hw = words(html.unescape(re.sub(r"<[^>]+>", " ", header)) + " " + " ".join(re.findall(r'href="([^"]+)"', header)))
            if kit:
                # The page writes a date as 30 Nov 2026 and the group by its name (Why direct): read both back.
                MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
                hw += " " + " ".join("%s-%02d-%02d" % (y, MON.index(mo) + 1, int(d)) for d, mo, y in re.findall(r"\b(\d{1,2}) (%s)[a-z]* (\d{4})\b" % "|".join(MON), hw))
                GROUPS = {"direct": "1 · Direct", "adjacent": "2 · Adjacent", "partners and influencers": "3 · Partners and influencers", "emerging and niche": "4 · Emerging and niche", "alternatives": "5 · Alternatives"}
                hw += " " + " ".join(GROUPS[g] for g in GROUPS if re.search(r"\bWhy " + g + r"\b", hw))
            fdh = dict(fields)
            # A store may write a marker before a value's word ("🟡 Moderate 3", "🔧 Implement"): the value is read by its word.
            unemo = lambda x: " ".join(re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D]", " ", x).split())
            if kit:
                # The header's meta line draws Talk or Implement and the threat score: compared exactly, not as words.
                hm = re.search(r"\b(High|Moderate|Low) (\d)/5", hw)
                ht = re.search(r"\b(Talk|Implement)\b", hw)
                ts = unemo(words(fdh.get("threat_score", "").strip().strip('"')))
                if ts:
                    # The score is its number, written alone or after its level word ("Moderate 3", "Moderate 3/5").
                    tsm = re.fullmatch(r"(?:(High|Moderate|Low)\s+)?([1-5])(?:/5)?", ts)
                    lvl = tsm and ("High" if tsm.group(2) in ("4", "5") else "Moderate" if tsm.group(2) == "3" else "Low")
                    need(tsm and (not tsm.group(1) or tsm.group(1) == lvl) and hm and hm.group(2) == tsm.group(2) and hm.group(1) == lvl, f"threat score differs in the page header: {fdh['threat_score']}")
                elif "threat_score" in fdh:
                    need(not hm, "the page header shows a threat the profile does not store")
                if unemo(words(fdh.get("talk_implement", "").strip().strip('"'))):
                    need(ht and ht.group(1) == unemo(words(fdh["talk_implement"].strip().strip('"'))), f"Talk/Implement differs in the page header: {fdh['talk_implement']}")
                elif "talk_implement" in fdh:
                    need(not ht, "the page header shows Talk or Implement the profile does not store")
            for k, v in fields:
                if kit and k in ("threat_score", "talk_implement"):
                    continue
                v = words(v.strip().strip('"').replace('\\"', '"'))  # a quote escaped inside a quoted value is a plain quote
                need(not v or re.search(r"(?<!\w)" + re.escape(v) + r"(?!\w)", hw) or (kit and unemo(v) and re.search(r"(?<!\w)" + re.escape(unemo(v)) + r"(?!\w)", unemo(hw))), f"field {k} missing from the page header: {v}")
if a.mode == "payload" and a.whats_for_us == "on":
    need(re.search(r"🌟 What's for us", t), "the What's for us line is on in configuration.md, but the page has none")
    need(teams, "the What's for us line is on: pass --teams with the team names from the about-us file")
for s in re.findall(r"🌟 What's for us:?\s*(.+)", t):
    m = re.search(r"\(([^)]+)\), because", s)
    need(m and (not teams or m.group(1) in teams), f"What's for us line needs 'Action (Team), because proof' with a team from the list: {s[:60]}")
print("PASS" if not err else "FAIL\n- " + "\n- ".join(err))
for n_ in notes:
    print(n_)
sys.exit(1 if err else 0)
