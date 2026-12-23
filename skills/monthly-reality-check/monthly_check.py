import re, sys, argparse
p = argparse.ArgumentParser()
p.add_argument("file")
p.add_argument("--teams", default="", help="team names from the about-us file, comma separated")
p.add_argument("--sections", default="", help="section headings the page must contain, separated by |")
a = p.parse_args()
t = open(a.file, encoding="utf-8").read()
err = []
def need(ok, msg):
    if not ok: err.append(msg)
for i, line in enumerate(t.splitlines(), 1):
    need(chr(8212) not in line, f"em dash on line {i}")
D = r"\d{1,2} [A-Z][a-z]+ \d{4}"
need(re.search(rf"Covers {D} to {D}", t), "window line missing: 'Covers [first day] to [last day]' in the opening context")
for h in [x.strip() for x in a.sections.split("|") if x.strip()]:
    need(h in t, f"section missing: {h}")
teams = [x.strip() for x in a.teams.split(",") if x.strip()]
for s in re.findall(r"🌟 What's for us:?\s*(.+)", t):
    m = re.search(r"\(([^)]+)\), because", s)
    need(m and (not teams or m.group(1) in teams), f"What's for us line needs 'Action (Team), because proof' with a team from the list: {s[:60]}")
# The lead section is titled by its count: One thing to remember, Two things to remember or The three things.
lines = t.splitlines()
COUNT = {"One thing to remember": 1, "Two things to remember": 2, "The three things": 3}
li = next((i for i, l in enumerate(lines) if re.match(r"^## 🎯 ", l)), None)
name = re.sub(r"^## 🎯 ", "", lines[li]).strip() if li is not None else ""
need(name in COUNT, f"the lead section is titled 🎯 One thing to remember, Two things to remember or The three things, not: {name or 'missing'}")
if name in COUNT:
    end = next((i for i in range(li + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    lead = lines[li + 1:end]
    need(any(re.match(rf"^\*Confirmed at the editorial gate on {D}\.( [^*]+)?\*$", l.strip()) for l in lead), "the lead section needs its grey line: Confirmed at the editorial gate on [date].")
    items = [l for l in lead if re.match(r"^\d+\. ", l)]
    if COUNT[name] == 1:
        # One learning is shown once, in full, inside the lead section: no numbered summary, no key learning section repeating it.
        need(not items, "with one learning, One thing to remember shows it in full, never as a numbered summary")
        need(any(re.match(r"^\*\*[^*].*\*\*\\?$", l.strip()) for l in lead), "with one learning, One thing to remember holds its bold thesis line")
        need(any(re.match(r"^(> )?\*\[[^\]]+\] .*\]\(https?://", l.strip()) for l in lead), "with one learning, One thing to remember holds its source block")
        need(any(l.strip() and not re.match(r"^(\*|>|#|-|\d+\. |\|)", l.strip()) for l in lead), "with one learning, One thing to remember holds its prose")
        nxt = lines[end].strip() if end < len(lines) else ""
        need(nxt == "## 🌐 What changed in the category", f"with one learning, no key learning section repeats it: One thing to remember is followed by the market lens, not: {nxt[3:] or 'nothing'}")
    else:
        need(len(items) == COUNT[name], f"{name} holds {len(items)} numbered item(s), so its heading does not follow the count")
# The Working record reads plainly: each part name stands alone, each item is a bold title then one or two plain lines.
NEW_PARTS = ["not kept this month", "dates to read with care", "what this month did not read"]
KEPT_PARTS = ["lost deals in the period", "direct competitors to recheck", "theme watch activity matrix",
              "follow-ups closed", "registry and record corrections"]
OLD_PARTS = [r"candidates? not selected", r"date traps? found", r"coverage gap(?:s)?"]  # retired names, as patterns
METHOD = [r"\bfor:", r"\bagainst:", r"\btopic[- ]pass", r"\bidentity look-?\s?back", r"\bstanding evidence"]
def plain(s):
    return " ".join(s.replace("**", "").replace("*", "").replace("`", "").split()).lower()
def label(s):
    return plain(re.sub(r"^#+\s*", "", s.strip().rstrip("\\").strip())).rstrip(":").strip()
wi = next((i for i, l in enumerate(lines) if re.match(r"^(?:#+\s*)?[*_]*\s*working record\b", l.strip().lower())), None)
if wi is not None:
    wr = []
    for l in lines[wi + 1:]:
        if l.strip() == "---" or l.startswith("## "):
            break
        wr.append(l)
    for w in sorted({m.group(0) for pat in METHOD for m in [re.search(pat, plain("\n".join(wr)))] if m}):
        err.append(f"the Working record is in plain words, never the method word '{w}'")
    for para in re.split(r"\n\s*\n", "\n".join(wr)):
        pl = [l.strip() for l in para.splitlines() if l.strip()]
        if not pl or all(l.startswith("|") for l in pl):
            continue
        for l in pl:
            if re.match(r"^[-*+] +\*\*", l):
                err.append(f"a Working record item is a bold title on its own line, never a bullet: {plain(l)[:60]}")
            if any(re.fullmatch(pat, label(l)) for pat in OLD_PARTS):
                err.append(f"the Working record uses an old part name: {label(l)}")
        titles = [l for l in pl if re.match(r"^\*\*[^*].*\*\*\\?$", l)]
        if len(titles) > 1:
            err.append(f"the Working record joins {len(titles)} titled items in one paragraph; each item is its own paragraph: {label(titles[0])[:60]}")
        elif titles and pl[0] == titles[0]:
            if label(pl[0]) in NEW_PARTS + KEPT_PARTS and any(not l.startswith("|") for l in pl[1:]):
                err.append(f"the Working record part name stands alone on its line, its items under it: {label(pl[0])}")
            else:
                n = len([l for l in pl[1:] if not l.startswith("|")])
                if n > 2:
                    err.append(f"a Working record item is a bold title then one or two plain lines, not {n}: {label(pl[0])[:60]}")
for line in lines:
    if re.search(r"^\*\*Bet[^*]*\*\*", line):
        need(all(k in line for k in ["Evidence class", "Conviction", "Distance"]), f"bet missing a tag: {line[:60]}")
print("PASS" if not err else "FAIL\n- " + "\n- ".join(err))
sys.exit(1 if err else 0)
