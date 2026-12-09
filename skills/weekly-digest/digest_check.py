import re, sys, argparse, html
p = argparse.ArgumentParser()
p.add_argument("mode", choices=["sheet", "payload", "parity"])
p.add_argument("file")
p.add_argument("--topics", default="", help="topic names from the watch list, comma separated")
p.add_argument("--teams", default="", help="team names from the about-us file, comma separated")
p.add_argument("--whats-for-us", default="off", choices=["on", "off"], help="the What's for us line setting in configuration.md")
p.add_argument("--rendered", default="", help="parity mode: the edition as published on a read layer, markdown or HTML")
p.add_argument("--sections", default="", help="section headings the payload must contain, separated by |")
p.add_argument("--view", default="", help="parity mode, a page on a Claude Artifact: the view key to check, a competitor identifier or an edition's view key")
p.add_argument("--fields", default="", help="parity mode, profile on Notion: the page properties as returned, a JSON object")
a = p.parse_args()
t = open(a.file, encoding="utf-8").read()
err = []
def need(ok, msg):
    if not ok: err.append(msg)
for i, line in enumerate(t.splitlines(), 1):
    need(chr(8212) not in line, f"em dash on line {i}")
teams = [x.strip() for x in a.teams.split(",") if x.strip()]
topics = [x.strip() for x in a.topics.split(",") if x.strip()]
if a.mode == "sheet":
    lines = [l for l in t.splitlines() if l.strip()]
    need(len(lines) > 1 and re.match(r"^\*\*🎯 Pick three signals to lead (digest #\d+|your first digest)\.\*\*$", lines[0]), "the sheet must open on its title: Pick three signals to lead digest #[N].")
    need(len(lines) > 1 and re.match(r"^\d+ signals? found, .+ to .+?\. (Good run\.|(Thin|Weak) run: [^.]+(\.[^.]+)*\.)$", lines[1].rstrip()), "the title needs one health line: [n] signals found, [dates]. Good run. | Thin run: ... | Weak run: ...")
    # The sheet does one job, the pick: improvement blocks wait for the message after the result.
    for banned in ["How you can improve quality today", "What this run learned", "New on your radar", "We're building your memory", "Writing layer read", "Low quality run", "What do you want to do next"]:
        need(banned not in t, f"sheet carries '{banned}', which belongs after the result")
    need(not re.search(r"^(Window|Read|Not read|Quality):", t, re.M), "the full readout waits for a request: the sheet shows the health line only")
    need(not re.search(r"Search incomplete", t), "an incomplete search shows no pick list")
    need(len(lines) > 1 and lines[-1].startswith("Details: "), "the sheet ends on a Details line")
    cands = re.split(r"^(?:\*\*)?[A-Z]\.(?:\*\*)? ", t, flags=re.M)[1:]
    for n, c in enumerate(cands, 1):
        if "Folded:" in c.split("\n", 1)[0]:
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
    if a.view:
        # A Claude profiles page holds every profile as a view: keep only this one.
        mv = re.search(r'(?is)<section[^>]*id="v-' + re.escape(a.view) + r'"[^>]*>(.*?)</section>', raw)
        need(mv, f"no view for {a.view} on the rendered page")
        raw = "<html><body>" + (mv.group(1) if mv else "") + "</body></html>"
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
        # The latest-signal fields must match the newest Signal history row, when the profile has that table.
        fd = {k: v.strip().strip('"') for k, v in fields}
        sh = re.search(r"(?s)^## [^\n]*Signal history\n(.*?)(?=^## |\Z)", t, re.M)
        srows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in (sh.group(1) if sh else "").splitlines() if re.match(r"\|\s*\d{4}-\d{2}(-\d{2})?\s*\|", l)]
        if srows and "latest_signal_on" in fd:
            top = max(srows, key=lambda c: c[0])
            need([fd.get("latest_signal_on", ""), fd.get("latest_signal", ""), fd.get("latest_signal_graded", "")] == [top[0], top[2], top[3]], f"latest-signal fields differ from the newest Signal history row: {top[0]}, {top[2]}, {top[3]}")
    raw_full, body = raw, re.sub(r"(?is)<(script|style)\b.*?</\1>", "", raw)
    r = plain(raw)
    heads = lambda x: [" ".join(h.replace("**", "").split()) for h in re.findall(r"^#{2,3} +(.+)$", x, re.M)]
    scores = lambda x: re.findall(r"(?:🗣️|🔧)[^\n·]*·\s*(?:🔴|🟡|⚪)[^\n]*?\d/5", x)
    for i, line in enumerate(r.splitlines(), 1):
        need(chr(8212) not in line, f"rendered: em dash on line {i}")
    need(heads(t) == heads(r), f"section headings differ: source {heads(t)} vs rendered {heads(r)}")
    legends = lambda x: [" ".join(re.sub(r"^\s*(?:>\s*)?(?:\d+\.\s+|[-*]\s+)?", "", l).replace("*", "").strip(" _").split()) for l in x.splitlines() if " · " in l and not re.search(r"\d/5", l)]
    need(legends(t) == legends(r), "legend lines differ between source and rendered")
    need([" ".join(x.split()) for x in scores(t)] == [" ".join(x.split()) for x in scores(r)], "scores or their order differ between source and rendered")
    marks = lambda x: re.findall(r"✏|🚩|✅|💚|⚠|So what for us", x.replace("\ufe0f", ""))
    need(marks(t) == marks(r), f"callouts differ between source and rendered: source {marks(t)} vs rendered {marks(r)}")
    if profile:
        # Shape: every table row, in order, and the Open questions block, compared as plain words.
        def words(s):
            s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
            return " ".join(re.sub(r"[|`*]", " ", s).split())
        rows = lambda x: [words(l) for l in x.splitlines() if l.strip().startswith("|") and not re.fullmatch(r"[\s|:-]+", l)]
        need(rows(t) == rows(r), "table rows differ between source and rendered")
        need(("Open questions" in t) == ("Open questions" in r), "Open questions present on one side only")
        links = lambda x: re.findall(r'\]\((https?://[^)\s]+)\)|<a\b[^>]*href="(https?://[^"]+)"', x)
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
                    need(bare(v) == bare(got), f"Notion property {names[k]} differs from the profile field {k}: {got!r} vs {v.strip()!r}")
        if header:
            hw = words(html.unescape(re.sub(r"<[^>]+>", " ", header)) + " " + " ".join(re.findall(r'href="([^"]+)"', header)))
            for k, v in fields:
                v = words(v.strip().strip('"'))
                need(not v or v in hw, f"field {k} missing from the page header: {v}")
if a.mode == "payload" and a.whats_for_us == "on":
    need(re.search(r"🌟 What's for us", t), "the What's for us line is on in configuration.md, but the page has none")
    need(teams, "the What's for us line is on: pass --teams with the team names from the about-us file")
for s in re.findall(r"🌟 What's for us:?\s*(.+)", t):
    m = re.search(r"\(([^)]+)\), because", s)
    need(m and (not teams or m.group(1) in teams), f"What's for us line needs 'Action (Team), because proof' with a team from the list: {s[:60]}")
print("PASS" if not err else "FAIL\n- " + "\n- ".join(err))
sys.exit(1 if err else 0)
