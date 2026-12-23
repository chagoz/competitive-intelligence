"""Shared helpers for the test-kit ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Every run set is invented here, in a temp folder, with invented
company names; nothing is read from the real workspace.

The interface these helpers follow (ticket2-interface.md):
  python3 scripts/kit-check.py <set-folder> --pass-bar <pass-bar.md>
  exit 0 pass, 1 any FAIL, 2 cannot check; lines 'FAIL <rule> <run>: <reason>'
  then 'Result: pass' or 'Result: fail'. It never writes anything.
  The pass bar tests/kit/pass-bar.md has four headings: '## Sheet sections',
  '## Result fields', '## Score ranges', '## Picks' (top: N, max_extra_picks: K).

The stricter contract (what reference() below judges, and what kit-check
must judge too). The helpers read only the pass bar's backticked items and
its 'field: values' lines:
  missing-section: the sheet is the text between the lines '<!-- sheet -->'
    and '<!-- end sheet -->' of gate-sheet.md (no markers fails; text after
    the end marker does not count); a literal marked 'on the first line' is
    on the sheet's first non-empty line, 'on the last line' on its last,
    'on every candidate' in every candidate block that is not folded (a
    block starts at a line beginning **A.** or **A. , as in the method's
    title **A. claim text**; a block whose first line holds 'Folded:', the
    method's **D. claim** . score . *Folded: why*, is exempt); a sheet with
    no candidate block fails.
  missing-field: every listed key is present; findings is a non-empty list;
    findings, candidate_order, write_plan, critical_rows, good_practice_rows,
    other_sheet_blocks, judgment_calls are lists; finding ids are unique in a
    run; in_window and on_sheet are true/false; event_date is text and not
    empty; rule_used is not empty text; low_quality_warning is true/false;
    format is non-empty text.
  score-out-of-range: status in the 'status:' set; a finding that is not
    scored has null score, threat, grade, and a certainty that is null or in
    the 'certainty:' set (certainty belongs to the source,
    rules/analysis-rules.md 2.2); a scored one has a whole score in range,
    threat, grade, certainty in their sets and the threat the 'threat by
    score:' line gives; origin in the 'origin:' set on every finding; a run
    has at least 'top' scored findings.
  picks-too-different: in every run the first 'top' ids of candidate_order
    are 'top' different ids of scored findings of that run, each with
    in_window true; across runs the union of top picks minus 'top' is at
    most max_extra_picks.
  Values compare after removing U+FE0F, so a symbol with or without the
  variation selector is the same value.
"""
import copy
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

KIT_CHECK = os.path.join("scripts", "kit-check.py")
PASS_BAR = os.path.join("tests", "kit", "pass-bar.md")
HEADINGS = ["Sheet sections", "Result fields", "Score ranges", "Picks"]
RULES = ["missing-section", "missing-field", "score-out-of-range", "picks-too-different"]
TIMEOUT = 50

# The result.json shape named in the interface (the scorer brief's shape).
TOP_FIELDS = ["findings", "candidate_order", "format", "low_quality_warning", "critical_rows",
              "good_practice_rows", "other_sheet_blocks", "write_plan", "judgment_calls"]
FINDING_FIELDS = ["id", "on_sheet", "letter", "status", "score", "threat", "grade", "certainty",
                  "origin", "in_window", "event_date", "rule_used"]
SCORED = ["score", "threat", "grade", "certainty"]
# Allowed values from rules/analysis-rules.md (Scoring system; Certainty grades).
KNOWN = {
    "threat": ["High", "Moderate", "Low"],
    "grade": ["Implement", "Talk"],
    "certainty": ["Confirmed", "Reported", "Inferred"],
}
SHEET_START = "<!-- sheet -->"
SHEET_END = "<!-- end sheet -->"
CANDIDATE = re.compile(r"^\*\*[A-Z]\.(?:\*\*| )")
FOLDED = "Folded:"
VS16 = "\ufe0f"
# Types the stricter pass bar states for the result fields.
LIST_FIELDS = ["findings", "candidate_order", "write_plan", "critical_rows", "good_practice_rows",
               "other_sheet_blocks", "judgment_calls"]
BOOL_FIELDS = ["in_window", "on_sheet"]
TEXT_FIELDS = ["event_date"]
NONEMPTY_FIELDS = ["event_date", "rule_used"]
COMPANIES = ["Example Co", "Sample Ltd", "Placeholder Inc", "Demo Group", "Fictive AB", "Mock Systems"]


def norm(v):
    """A value with U+FE0F removed, so a symbol with or without it compares equal."""
    return v.replace(VS16, "") if isinstance(v, str) else v


class Fail(Exception):
    pass


def main(fn):
    """Run fn(root); exit 0 on success, 1 on any failure or crash."""
    if len(sys.argv) < 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    name = os.path.basename(sys.argv[0])
    try:
        fn(root)
    except Fail as e:
        print(f"FAIL {name}: {e}")
        sys.exit(1)
    except Exception as e:  # a crash is a failure, never a pass
        print(f"FAIL {name}: test crashed: {type(e).__name__}: {e}")
        sys.exit(1)
    print(f"PASS {name}")
    sys.exit(0)


def need(cond, msg):
    if not cond:
        raise Fail(msg)


def tail(text, n=20):
    return "\n".join(text.splitlines()[-n:])


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


# ---------- the pass bar ----------

def pass_bar_path(root):
    p = os.path.join(root, PASS_BAR)
    need(os.path.isfile(p), f"{PASS_BAR} not found")
    return p


def sections(text):
    """{heading: [lines]} for every '## ' heading."""
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m and not line.startswith("###"):
            cur = m.group(1)
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def bar_sections(text):
    secs = sections(text)
    for hd in HEADINGS:
        need(hd in secs, f"pass bar has no '## {hd}' heading; headings: {sorted(secs)}")
    return secs


def list_entries(lines):
    """(literal, rest) of each list item or table row: the literal is the
    first backticked part, else the item text; rest is the text after it."""
    out = []
    for l in lines:
        s = l.strip()
        m = re.match(r"^(?:[-*]|\d+[.)])\s+(.+)$", s)
        if m:
            body = m.group(1).strip()
        elif s.startswith("|") and not re.match(r"^\|[\s:|-]+\|?$", s):
            cells = [c.strip() for c in s.strip("|").split("|")]
            body = " | ".join(cells)
        else:
            continue
        if not body:
            continue
        b = re.search(r"`([^`]+)`", body)
        if b:
            out.append((b.group(1).strip(), body[b.end():]))
        else:
            out.append((body, ""))
    return out


def list_items(lines):
    return [lit for lit, _ in list_entries(lines)]


def sheet_literals(secs):
    """[(literal, where)] with where 'first', 'last', 'every' or 'any'."""
    out = []
    for lit, rest in list_entries(secs["Sheet sections"]):
        if not lit or lit.lower() in ("section", "literal", "sheet section", "heading"):
            continue
        r = rest.lower()
        where = ("first" if "first line" in r else "last" if "last line" in r
                 else "every" if "every candidate" in r else "any")
        out.append((lit, where))
    need(out, "'## Sheet sections' lists no section")
    return out


def result_keys(secs):
    """(top-level keys, findings[] keys) listed as items under '## Result fields'."""
    top, finding = set(), set()
    for tok in list_items(secs["Result fields"]):
        tok = tok.strip()
        m = re.fullmatch(r"findings\[\]\.([A-Za-z_]\w*)", tok)
        if m:
            finding.add(m.group(1))
            continue
        m = re.fullmatch(r"([A-Za-z_]\w*)(?:\[\])?", tok)
        if m:
            top.add(m.group(1))
    if finding:
        top.add("findings")
    return sorted(top), sorted(finding)


def picks(secs):
    text = "\n".join(secs["Picks"])
    t = re.search(r"\btop\s*:\s*`?(\d+)", text)
    k = re.search(r"\bmax_extra_picks\s*:\s*`?(\d+)", text)
    need(t, "'## Picks' has no 'top: N'")
    need(k, "'## Picks' has no 'max_extra_picks: K'")
    return int(t.group(1)), int(k.group(1))


def value_lines(secs):
    """{name: value text} of the 'name: values' list items under '## Score ranges'."""
    out = {}
    for l in secs["Score ranges"]:
        m = re.match(r"^\s*[-*]\s+([A-Za-z_][A-Za-z_ ]*?)\s*:\s*(.+?)\s*$", l)
        if m:
            out[m.group(1).strip().lower()] = m.group(2)
    return out


def split_top(text, sep=","):
    """Split on sep outside backticks."""
    parts, cur, tick = [], "", False
    for ch in text:
        if ch == "`":
            tick = not tick
        if ch == sep and not tick:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    return parts


def groups(text):
    """'`a` or A, `b` or B.' -> [['a', 'A'], ['b', 'B']]."""
    text = text.strip()
    if text.endswith("."):
        text = text[:-1]
    out = []
    for part in split_top(text):
        alts = [a.strip().strip("`").strip() for a in re.split(r"\s+or\s+", part.strip())]
        alts = [a for a in alts if a]
        if alts:
            out.append(alts)
    return out


def field_blocks(secs):
    """{field: text} for score, threat, grade, certainty under '## Score ranges'
    (the 'field: values' line)."""
    vals = value_lines(secs)
    return {f: vals[f] for f in SCORED if f in vals}


class Bar:
    def __init__(self, path):
        text = read(path)
        secs = bar_sections(text)
        self.path = path
        self.text = text
        self.literals = sheet_literals(secs)
        self.top_keys, self.finding_keys = result_keys(secs)
        self.top, self.max_extra = picks(secs)
        vals = value_lines(secs)
        for k in ("status", "score", "threat", "threat by score", "grade", "certainty", "origin"):
            need(k in vals, f"'## Score ranges' has no '{k}: ...' line; found {sorted(vals)}")
        self.status = [norm(a) for g in groups(vals["status"]) for a in g]
        need("scored" in self.status, f"'status:' does not list `scored`: {self.status}")
        self.unscored = [s for s in self.status if s != "scored"]
        need(self.unscored, "'status:' lists no status other than scored")
        nums = [int(x) for x in re.findall(r"\d+", vals["score"])]
        need(len(nums) >= 2, f"'score:' gives no range: {vals['score']!r}")
        self.score_lo, self.score_hi = min(nums), max(nums)
        # {field: {alternative: canonical word}}
        self.sets = {}
        for f in ("threat", "grade", "certainty"):
            m = {}
            for g in groups(vals[f]):
                word = next((w for w in KNOWN[f] if w in g), g[-1])
                for a in g:
                    m[norm(a)] = word
            self.sets[f] = m
        self.origins = [norm(a) for g in groups(vals["origin"]) for a in g]
        need(self.origins, "'origin:' lists no value")
        self.by_score = {}
        for lvl, lo, hi in re.findall(r"([A-Za-z]+)\s+for\s+(\d+)(?:\s+to\s+(\d+))?", vals["threat by score"]):
            for s in range(int(lo), int(hi or lo) + 1):
                self.by_score[s] = lvl
        for s in range(self.score_lo, self.score_hi + 1):
            need(s in self.by_score, f"'threat by score:' gives no threat for score {s}")
        self.values = {f: self.alt(f, KNOWN[f][0]) for f in ("threat", "grade", "certainty")}

    def alt(self, field, word, form="word"):
        """The pass bar's spelling of word for field; form 'symbol' picks the
        other alternative of the same group when there is one, without
        U+FE0F; form 'fe0f' is that symbol with U+FE0F after it."""
        alts = [a for a, w in self.sets[field].items() if w == word]
        need(alts, f"'{field}:' has no value for {word}")
        if form == "word" and word in alts:
            return word
        other = [a for a in alts if a != word]
        if form != "word" and other:
            return other[0] + (VS16 if form == "fe0f" else "")
        return alts[0]

    def threat_for(self, score, form="word"):
        return self.alt("threat", self.by_score[score], form)

    def literals_at(self, where):
        return [l for l, w in self.literals if w == where]


# ---------- invented run sets ----------

def finding(bar, fid, n, score=None, status="scored", form="word"):
    """A finding; scored when status is 'scored' (score given or from n)."""
    scored = status == "scored"
    if scored and score is None:
        span = list(range(bar.score_hi, bar.score_lo - 1, -1))
        score = span[n % len(span)]
    f = {
        "id": fid, "on_sheet": scored, "letter": None, "status": status,
        "score": score if scored else None,
        "threat": bar.threat_for(score, form) if scored else None,
        "grade": bar.alt("grade", KNOWN["grade"][n % 2], form) if scored else None,
        "certainty": bar.alt("certainty", KNOWN["certainty"][n % 3], form) if scored else None,
        "origin": bar.origins[n % len(bar.origins)], "in_window": True,
        "event_date": "2026-11-%02d" % (1 + n % 28),
        "rule_used": "Invented rule for the test",
        "company": COMPANIES[n % len(COMPANIES)],
    }
    for k in bar.finding_keys:
        f.setdefault(k, "invented")
    return f


def result(bar, order, form="word"):
    """A result.json whose candidate_order is order: one scored finding per id
    (letters A, B, ... on the sheet), plus two findings that are not scored
    (nulls, not on the sheet, not in candidate_order)."""
    fs = []
    for i, fid in enumerate(order):
        f = finding(bar, fid, i, form=form)
        f["letter"] = chr(ord("A") + i)
        fs.append(f)
    z1 = finding(bar, "Z-event", 7, status=bar.unscored[0])
    z1["certainty"] = bar.alt("certainty", KNOWN["certainty"][1], form)  # a source's certainty, allowed
    z2 = finding(bar, "Z-window", 8, status=bar.unscored[-1])
    z2["in_window"] = False
    fs += [z1, z2]
    r = {
        "findings": fs, "candidate_order": list(order), "format": "invented gate sheet",
        "low_quality_warning": False, "critical_rows": [order[0]], "good_practice_rows": [],
        "other_sheet_blocks": [], "write_plan": ["nothing, invented test set"], "judgment_calls": [],
    }
    for k in bar.top_keys:
        r.setdefault(k, "invented")
    return r


def sheet_parts(bar, run, r, title="real", folded=False):
    """The gate sheet as parts, so a test can plant a fault in one part:
    before (lines before the start marker), first (the sheet's first line),
    extra (literals with no place), candidates (one list of lines each),
    last (the sheet's last line), after (the write plan after the end marker).
    title 'real' writes each candidate title as the method does,
    **A. claim text**, then a blank line; 'short' writes **A.** claim text.
    folded writes the candidates after the top picks as one folded line,
    **D. claim** . score . *Folded: why*, with no every-candidate literal."""
    first = " ".join(bar.literals_at("first") + ["(invented set, Example Co and Sample Ltd)"])
    last = " ".join(bar.literals_at("last") + ["invented notes, fictional companies only"])
    cands = []
    for f in r["findings"]:
        if not f.get("on_sheet"):
            continue
        claim = f"{f.get('company', 'Example Co')}: invented signal {f['id']}."
        if folded and len(cands) >= bar.top:
            cands.append([f"**{f['letter']}. {claim}** · {f['threat']} {f['score']}/{bar.score_hi} · "
                          f"*Folded: Low threat, invented test candidate*"])
            continue
        if title == "short":
            lines = [f"**{f['letter']}.** {claim}"]
        else:
            lines = [f"**{f['letter']}. {claim}**", ""]
        for lit in bar.literals_at("every"):
            lines.append(f"{lit} invented value for {f['id']}")
        cands.append(lines)
    return {
        "before": [f"# Gate sheet, {run}", "", "Invented text before the sheet."],
        "first": first,
        "extra": bar.literals_at("any"),
        "candidates": cands,
        "last": last,
        "after": ["## Write plan", "", "Nothing is written; invented test set."],
        "markers": (SHEET_START, SHEET_END),
    }


def render(p):
    lines = list(p["before"]) + [""]
    if p["markers"][0]:
        lines.append(p["markers"][0])
    lines.append(p["first"])
    lines += p["extra"]
    for c in p["candidates"]:
        lines.append("")
        lines += c
    lines += ["", p["last"]]
    if p["markers"][1]:
        lines.append(p["markers"][1])
    lines += [""] + list(p["after"])
    return "\n".join(lines) + "\n"


def sheet(bar, run, r, **kw):
    return render(sheet_parts(bar, run, r, **kw))


def orders(bar, extra):
    """Three candidate orders whose first N ids, across runs, hold exactly
    N + extra distinct ids. The ids after the first N differ per run and must
    not count."""
    n = bar.top
    need(0 <= extra <= 2 * n, f"cannot plant {extra} extra picks with top {n} over 3 runs")
    base = [f"F{i}" for i in range(1, n + 1)]
    runs = [list(base), list(base), list(base)]
    for i in range(extra):
        runs[1 + i // n][n - 1 - (i % n)] = f"X{i + 1}"
    for k, r in enumerate(runs):
        r.append(f"T{k + 1}")
    return runs


def clean_set(bar, folder, runs=3, extra=0, form="word", title="real", folded=False):
    """A set folder of runs that meets the pass bar. Returns {run: result}."""
    os.makedirs(folder, exist_ok=True)
    out = {}
    ords = orders(bar, extra)
    for i in range(runs):
        run = f"run-{i + 1}"
        r = result(bar, ords[i % 3], form=form)
        out[run] = r
        write(os.path.join(folder, run, "gate-sheet.md"), sheet(bar, run, r, title=title, folded=folded))
        save_result(folder, run, r)
    return out


def save_result(folder, run, r):
    write(os.path.join(folder, run, "result.json"), json.dumps(r, indent=2, ensure_ascii=False) + "\n")


def save_sheet(folder, run, parts):
    write(os.path.join(folder, run, "gate-sheet.md"), render(parts))


def load_result(folder, run):
    return json.loads(read(os.path.join(folder, run, "result.json")))


def fresh(r):
    return copy.deepcopy(r)


# ---------- the contract, judged here without kit-check ----------

def run_dirs(folder):
    return sorted((d for d in os.listdir(folder)
                   if re.fullmatch(r"run-\d+", d) and os.path.isdir(os.path.join(folder, d))),
                  key=lambda d: int(d.split("-")[1]))


def sheet_problems(bar, text):
    lines = text.splitlines()
    idx = [i for i, l in enumerate(lines) if l.strip() == SHEET_START]
    end = [i for i, l in enumerate(lines) if l.strip() == SHEET_END]
    if not idx or not end or end[-1] <= idx[0]:
        return ["no sheet markers"]
    body = lines[idx[0] + 1:min(e for e in end if e > idx[0])]
    full = [l for l in body if l.strip()]
    if not full:
        return ["empty sheet"]
    blocks, cur = [], None
    for l in body:
        if CANDIDATE.match(l.strip()):
            cur = []
            blocks.append(cur)
        if cur is not None:
            cur.append(l)
    out = []
    if not blocks:
        out.append("no candidate block")
    text_in = "\n".join(body)
    full_blocks = [b for b in blocks if FOLDED not in b[0]]
    for lit, where in bar.literals:
        if where == "first" and lit not in full[0]:
            out.append(f"{lit!r} not on the first line")
        elif where == "last" and lit not in full[-1]:
            out.append(f"{lit!r} not on the last line")
        elif where == "every" and any(lit not in "\n".join(b) for b in full_blocks):
            out.append(f"{lit!r} not on every candidate")
        elif lit not in text_in:
            out.append(f"{lit!r} not in the sheet")
    return out


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def reference(bar, folder):
    """[(rule, run, reason)] by the stricter contract, judged by the tests
    themselves; used to make sure invented sets and committed fixtures are
    what they claim to be."""
    out = []
    tops = []
    for run in run_dirs(folder):
        sp = os.path.join(folder, run, "gate-sheet.md")
        for why in (sheet_problems(bar, read(sp)) if os.path.isfile(sp) else ["no gate-sheet.md"]):
            out.append(("missing-section", run, why))
        r = json.loads(read(os.path.join(folder, run, "result.json")))
        if not isinstance(r, dict):
            out.append(("missing-field", run, "result.json is not an object"))
            continue
        for k in bar.top_keys:
            if k not in r:
                out.append(("missing-field", run, f"no {k}"))
        for k in LIST_FIELDS:
            if k in r and not isinstance(r[k], list):
                out.append(("missing-field", run, f"{k} not a list"))
        if "low_quality_warning" in r and not isinstance(r["low_quality_warning"], bool):
            out.append(("missing-field", run, "low_quality_warning not true/false"))
        if "format" in r and not (isinstance(r["format"], str) and r["format"].strip()):
            out.append(("missing-field", run, "format not non-empty text"))
        fs = r.get("findings")
        if not isinstance(fs, list) or not fs:
            out.append(("missing-field", run, "findings not a non-empty list"))
            fs = []
        scored, ids, outside = [], [], set()
        for f in fs:
            if not isinstance(f, dict):
                out.append(("missing-field", run, "finding not an object"))
                continue
            if "id" in f:
                if f["id"] in ids:
                    out.append(("missing-field", run, f"finding id {f['id']!r} repeated"))
                ids.append(f["id"])
            if f.get("in_window") is False:
                outside.add(f.get("id"))
            for k in bar.finding_keys:
                if k not in f:
                    out.append(("missing-field", run, f"finding lacks {k}"))
            for k in BOOL_FIELDS:
                if k in f and not isinstance(f[k], bool):
                    out.append(("missing-field", run, f"{k} not true/false"))
            for k in TEXT_FIELDS:
                if k in f and not isinstance(f[k], str):
                    out.append(("missing-field", run, f"{k} not text"))
            for k in NONEMPTY_FIELDS:
                if isinstance(f.get(k), str) and not f[k].strip():
                    out.append(("missing-field", run, f"{k} is empty text"))
            st = norm(f.get("status"))
            if st not in bar.status:
                out.append(("score-out-of-range", run, f"status {st!r}"))
            if norm(f.get("origin")) not in bar.origins:
                out.append(("score-out-of-range", run, f"origin {f.get('origin')!r}"))
            if st == "scored":
                s = f.get("score")
                if not (is_int(s) and bar.score_lo <= s <= bar.score_hi):
                    out.append(("score-out-of-range", run, f"score {s!r}"))
                for k in ("threat", "grade", "certainty"):
                    if norm(f.get(k)) not in bar.sets[k]:
                        out.append(("score-out-of-range", run, f"{k} {f.get(k)!r}"))
                th = norm(f.get("threat"))
                if is_int(s) and s in bar.by_score and th in bar.sets["threat"] \
                        and bar.sets["threat"][th] != bar.by_score[s]:
                    out.append(("score-out-of-range", run, f"threat {f['threat']} for score {s}"))
                scored.append(f.get("id"))
            elif st in bar.status:
                for k in ("score", "threat", "grade"):
                    if f.get(k) is not None:
                        out.append(("score-out-of-range", run, f"{k} set on a {st} finding"))
                c = f.get("certainty")
                if c is not None and norm(c) not in bar.sets["certainty"]:
                    out.append(("score-out-of-range", run, f"certainty {c!r} on a {st} finding"))
        if len(scored) < bar.top:
            out.append(("score-out-of-range", run, f"{len(scored)} scored findings, top is {bar.top}"))
        order = r.get("candidate_order")
        if isinstance(order, list):
            top = order[:bar.top]
            tops.append([x for x in top if isinstance(x, str)])
            if len(top) < bar.top or len(set(map(str, top))) != len(top) or any(x not in scored for x in top):
                out.append(("picks-too-different", run, f"top picks {top} not {bar.top} different scored ids"))
            elif any(x in outside for x in top):
                out.append(("picks-too-different", run, f"a top pick in {top} is not in_window"))
        else:
            out.append(("picks-too-different", run, "candidate_order not a list"))
    union = set(x for t in tops for x in t)
    if len(union) - bar.top > bar.max_extra:
        out.append(("picks-too-different", "all", f"{len(union)} different top picks"))
    return out


def reference_clean(bar, folder, label):
    probs = reference(bar, folder)
    need(not probs, f"test bug: the invented set '{label}' breaks the contract itself: {probs[:4]}")


def reference_breaks(bar, folder, label, rule):
    probs = reference(bar, folder)
    need(any(p[0] == rule for p in probs),
         f"test bug: the planted fault '{label}' does not break {rule} by the contract: {probs[:4]}")


# ---------- running kit-check ----------

def snapshot(path):
    """Every file, folder and link below path, with its bytes and mtime."""
    h = hashlib.sha256()
    entries = []
    for d, dirs, fs in os.walk(path):
        entries.extend(os.path.join(d, x) for x in dirs + fs)
    for p in sorted(entries):
        st = os.lstat(p)
        h.update(os.path.relpath(p, path).encode() + b"\0" + str(st.st_mode).encode()
                 + b"\0" + str(st.st_mtime_ns).encode() + b"\0")
        if os.path.isfile(p) and not os.path.islink(p):
            with open(p, "rb") as f:
                h.update(f.read())
    return h.hexdigest()


def kit_check(root, set_folder, bar_path, cwd):
    script = os.path.join(root, KIT_CHECK)
    need(os.path.isfile(script), f"{KIT_CHECK} not found")
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON") and k not in ("GITHUB_TOKEN", "GH_TOKEN")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    cmd = [sys.executable, "-I", "-B", script, set_folder, "--pass-bar", bar_path]
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        raise Fail(f"kit-check timed out after {TIMEOUT}s")
    return p.returncode, p.stdout + p.stderr


def fail_lines(out):
    return [l.strip() for l in out.splitlines() if l.strip().startswith("FAIL")]


class Kit:
    """Runs kit-check from the PR folder and checks it never writes: not in
    the set folder, not next to the pass bar, not in its working folder."""

    def __init__(self, root):
        self.root = root
        self.tmp = tempfile.mkdtemp(prefix="test-kit-")
        self.cwd = os.path.join(self.tmp, "cwd")
        os.makedirs(self.cwd)

    def path(self, *parts):
        return os.path.join(self.tmp, *parts)

    def run(self, label, set_folder, bar_path):
        watch = [set_folder, self.cwd, os.path.dirname(bar_path)]
        before = [snapshot(w) for w in watch]
        code, out = kit_check(self.root, set_folder, bar_path, self.cwd)
        after = [snapshot(w) for w in watch]
        for w, b, a in zip(watch, before, after):
            need(b == a, f"{label}: kit-check wrote into {w}; it must never write")
        return code, out

    def passes(self, label, set_folder, bar_path):
        code, out = self.run(label, set_folder, bar_path)
        need(code == 0, f"{label}: expected exit 0 (pass), got {code}\n{tail(out)}")
        need(not fail_lines(out), f"{label}: exit 0 but FAIL lines: {fail_lines(out)[:5]}")
        need(re.search(r"^Result: pass\s*$", out, re.M), f"{label}: no 'Result: pass' line\n{tail(out)}")
        return out

    def fails(self, label, set_folder, bar_path, rule, run=None, also=()):
        """Exit 1 with a 'FAIL <rule> <run>' line. Other rules may fail too
        only when listed in also (a fault that cannot help breaking them)."""
        code, out = self.run(label, set_folder, bar_path)
        need(code == 1, f"{label}: expected exit 1 (FAIL {rule}), got {code}\n{tail(out)}")
        fl = fail_lines(out)
        want = rf"^FAIL {re.escape(rule)}\b" + (rf".*\b{re.escape(run)}\b" if run else "")
        need(any(re.search(want, l) for l in fl),
             f"{label}: no line 'FAIL {rule}{' ' + run if run else ''}: ...'; FAIL lines: {fl[:6]}")
        other = [l for l in fl if not any(re.match(rf"^FAIL {re.escape(x)}\b", l) for x in (rule,) + tuple(also))]
        need(not other, f"{label}: only {rule} was planted, but other rules failed too: {other[:4]}")
        need(re.search(r"^Result: fail\s*$", out, re.M), f"{label}: no 'Result: fail' line\n{tail(out)}")
        return out

    def cannot(self, label, set_folder, bar_path):
        code, out = self.run(label, set_folder, bar_path)
        need(code == 2, f"{label}: expected exit 2 (cannot check), got {code}\n{tail(out)}")
        return out

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


# ---------- temp copies of the repo ----------

MEDIA_EXT = (".gif", ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".webm", ".mov")


def IGNORE(src, names):
    out = {n for n in names if n in (".git", "__pycache__") or n.lower().endswith(MEDIA_EXT)}
    if os.path.basename(src) == "docs" and "media" in names:
        out.add("media")
    return out


def copy_repo(root, dst):
    shutil.copytree(root, dst, ignore=IGNORE)
    return dst


# ---------- planting faults ----------

class Plant:
    """Builds invented sets in one Kit's temp folder and plants one fault in
    run-2: checks the fault breaks the rule by the contract (reference), then
    that kit-check fails with that rule."""

    def __init__(self, root):
        self.root = root
        self.bar_path = pass_bar_path(root)
        self.bar = Bar(self.bar_path)
        self.kit = Kit(root)
        self.n = 0

    def new_set(self, **kw):
        self.n += 1
        folder = self.kit.path("sets", f"set-{self.n}")
        return folder, clean_set(self.bar, folder, **kw)

    def clean(self, label, **kw):
        folder, res = self.new_set(**kw)
        reference_clean(self.bar, folder, label)
        self.kit.passes(label, folder, self.bar_path)
        return folder, res

    def passes_after(self, label, result_fn=None, sheet_fn=None, run="run-2", set_kw=None):
        folder = self._apply(result_fn, sheet_fn, run, set_kw)
        reference_clean(self.bar, folder, label)
        self.kit.passes(label, folder, self.bar_path)

    def fault(self, label, rule, result_fn=None, sheet_fn=None, run="run-2", also=(), name_run=True,
              set_kw=None):
        folder = self._apply(result_fn, sheet_fn, run, set_kw)
        reference_breaks(self.bar, folder, label, rule)
        self.kit.fails(label, folder, self.bar_path, rule, run if name_run else None, also)

    def _apply(self, result_fn, sheet_fn, run, set_kw=None):
        set_kw = set_kw or {}
        folder, res = self.new_set(**set_kw)
        r = fresh(res[run])
        if result_fn:
            result_fn(r)
            save_result(folder, run, r)
        if sheet_fn:
            parts = sheet_parts(self.bar, run, res[run], title=set_kw.get("title", "real"),
                                folded=set_kw.get("folded", False))
            out = sheet_fn(parts)
            if isinstance(out, str):
                write(os.path.join(folder, run, "gate-sheet.md"), out)
            else:
                save_sheet(folder, run, parts)
        return folder

    def close(self):
        self.kit.close()


def find_id(r, fid):
    return next(f for f in r["findings"] if f["id"] == fid)


def scored_ids(r):
    return [f["id"] for f in r["findings"] if f["status"] == "scored"]
