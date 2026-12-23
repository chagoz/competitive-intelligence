"""C5: a corporate event keeps its Talk or Implement on the weekly sheet and in the digest, still with no threat
score. The weekly digest's write plan writes each corporate event row with Talk or Implement judged per §2.5; the
candidate sheet's Score field for a corporate event shows the mark with its marker before "no threat score"; the
digest template's Competitor pulse entry holding only corporate events carries the mark, still unscored; the
operating rules' Resolve before research says a TO GRADE line stops nothing and the next monthly check or full
profile update grades the rows; the Groundline examples (weekly digest, its page, the Cyclometric profile) carry
the mark on the corporate event, the same mark everywhere, and no threat score.

Every check reads <pr_root>'s files only. Meaning-bearing tokens are asserted, never whole sentences.

Run: python3 -I -B tests/tickets/every-row-talk-implement/test_C5.py <pr_root>
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

DIGEST_SKILL = "skills/weekly-digest/SKILL.md"
DIGEST_TEMPLATE = "templates/digest-template-structure.md"
OPERATING = "rules/operating-rules.md"
EX_DIGEST = "docs/examples/groundline-weekly-digest.md"
EX_PAGE = "docs/examples/groundline-digest-page.html"
EX_PROFILE = "docs/examples/groundline-profiles/cyclometric.md"

TALK = re.compile(r"\bTalk\b")
IMPL = re.compile(r"\bImplement\b")
LABEL = re.compile(r"Talk\s*(?:/|or|and)\s*Implement", re.I)  # the label or the choice, never a value
MARKED = re.compile(r"(?:🔧\ufe0f?\s*\**\s*Implement|🗣\ufe0f?\s*\**\s*Talk)")
CORP = re.compile(r"\b(?:corporate|company)\s+events?\b", re.I)
NO_SCORE = re.compile(r"\bno\s+(?:threat\s+)?score|\bnot\s+scored|\bnever\s+scored|\bunscored|"
                      r"\bwithout\s+(?:a\s+|any\s+)?(?:threat\s+)?score", re.I)
NO_STOP = re.compile(r"\bstops?\s+nothing|\bnever\s+stops?|\bdoes\s+not\s+stop|\bdoesn't\s+stop|\bnot\s+stop|"
                     r"\bnever\s+(?:a\s+)?(?:failure|blocks?|holds?)|\bblocks\s+nothing|\bholds\s+nothing", re.I)
THREAT = re.compile(r"\d\s*/\s*5|[🔴🟡⚪]|\b(?:High|Moderate|Low)\s+threat\b|threat\s+\d")


def paragraphs(text):
    """Paragraphs and list items, each on one line."""
    return [" ".join(p.split()) for p in re.split(r"\n\s*\n|\n(?=\s*[-*]\s)", text) if p.strip()]


def sentences(par):
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[*`(\"A-Z0-9])", par) if s.strip()]


def has_ti(s):
    return bool(TALK.search(s) and IMPL.search(s))


def values(s):
    """Talk / Implement used as a value, the label 'Talk/Implement' and the choice 'Talk or Implement' left out."""
    s = LABEL.sub(" ", s)
    return {w for w, rx in (("Talk", TALK), ("Implement", IMPL)) if rx.search(s)}


def write_plan(root):
    text = h.read(root, DIGEST_SKILL)
    pars = [p for p in paragraphs(text)
            if CORP.search(p) and re.search(r"write plan", p, re.I) and re.search(r"Signal history", p)
            and "2.5" in p]
    if not pars:
        return [f"{DIGEST_SKILL}: no paragraph says a corporate event is one line in the write plan, per §2.5, "
                "written to the Signal history"]
    if any(has_ti(p) for p in pars):
        return []
    return [f"{DIGEST_SKILL}: the write-plan paragraph for a corporate event does not say the row is written with "
            f"Talk or Implement judged per §2.5: {pars[0][:300]}"]


def sheet_score(root):
    text = h.read(root, DIGEST_SKILL)
    pars = [p for p in paragraphs(text) if re.search(r"no\s+threat\s+score", p, re.I) and CORP.search(p)]
    if not pars:
        return [f"{DIGEST_SKILL}: no paragraph says what a corporate event's Score field reads on the candidate "
                "sheet (the words 'no threat score' are gone)"]
    for p in pars:
        at = [m.start() for m in re.finditer(r"no\s+threat\s+score", p, re.I)][-1]
        if MARKED.search(p[:at]):
            return []
    return [f"{DIGEST_SKILL}: a corporate event's Score field on the candidate sheet shows no Talk or Implement "
            f"mark with its marker (🔧 Implement or 🗣️ Talk) before 'no threat score', so the sheet loses the mark: "
            f"{pars[0][:300]}"]


def template_pulse(root):
    text = h.read(root, DIGEST_TEMPLATE)
    sents = [s for p in paragraphs(text) for s in sentences(p)
             if re.search(r"\bonly\s+(?:corporate|company)\s+events\b", s, re.I)]
    if not sents:
        return [f"{DIGEST_TEMPLATE}: no sentence says what a pulse entry holding only corporate events carries"]
    errs = []
    if not any(has_ti(s) or MARKED.search(s) for s in sents):
        errs.append(f"{DIGEST_TEMPLATE}: a Competitor pulse entry holding only corporate events does not carry the "
                    f"Talk or Implement mark: {sents[0][:300]}")
    if not any(NO_SCORE.search(s) for s in sents):
        errs.append(f"{DIGEST_TEMPLATE}: the sentence on a pulse entry holding only corporate events no longer says "
                    f"it has no threat score: {sents[0][:300]}")
    return errs


def resolve_before_research(root):
    text = h.read(root, OPERATING)
    pars = [p for p in paragraphs(text) if re.search(r"\*\*Resolve before research\.?\*\*", p)]
    if not pars:
        return [f"{OPERATING}: no paragraph 'Resolve before research' (§11)"]
    p = pars[0]
    ss = sentences(p)
    idx = [i for i, s in enumerate(ss) if "TO GRADE" in s]
    if not idx:
        return [f"{OPERATING}, Resolve before research: names TO FIX and TO LINK lines but not a TO GRADE line"]
    near = " ".join(ss[i] + " " + (ss[i + 1] if i + 1 < len(ss) else "") for i in idx)
    errs = []
    if not NO_STOP.search(near):
        errs.append(f"{OPERATING}, Resolve before research: the TO GRADE sentence does not say it stops nothing: "
                    f"{near[:300]}")
    if not (re.search(r"\bmonthly\b", near, re.I) and re.search(r"\bprofile\b", near, re.I)):
        errs.append(f"{OPERATING}, Resolve before research: the TO GRADE sentence does not say the next monthly "
                    f"check or full profile update grades the rows: {near[:300]}")
    return errs


def example_digest(root):
    text = h.read(root, EX_DIGEST)
    m = re.search(r"(?ms)^###\s+Cyclometric\s*$(.*?)(?=^#{1,3}\s|^\*\*Other competitors|\Z)", text)
    if not m:
        raise h.Fail(f"{EX_DIGEST}: no Competitor pulse entry for Cyclometric")
    entry = m.group(1)
    errs = []
    if not re.search(r"partnership", entry, re.I):
        errs.append(f"{EX_DIGEST}: the Cyclometric pulse entry no longer holds its partnership (corporate event)")
    got = values(entry)
    if len(got) != 1:
        errs.append(f"{EX_DIGEST}: the Cyclometric pulse entry, which holds only a corporate event, carries "
                    f"{'no' if not got else 'both'} Talk or Implement mark (exactly one wanted): {entry.strip()[:300]}")
    if THREAT.search(entry):
        errs.append(f"{EX_DIGEST}: the Cyclometric pulse entry carries a threat score, though a corporate event is "
                    f"never scored: {entry.strip()[:300]}")
    return errs, got


def example_page(root):
    text = h.read(root, EX_PAGE)
    sec = re.search(r'(?s)<section class="sec" id="competitor-pulse">(.*?)</section>', text)
    if not sec:
        raise h.Fail(f"{EX_PAGE}: no Competitor pulse section")
    arts = [a for a in re.findall(r"(?s)<article\b.*?</article>", sec.group(1)) if "#cyclometric" in a]
    if not arts:
        raise h.Fail(f"{EX_PAGE}: no Competitor pulse entry for Cyclometric")
    art = arts[0]
    plain = html.unescape(re.sub(r"<[^>]+>", " ", art))
    errs = []
    got = values(plain)
    if len(got) != 1:
        errs.append(f"{EX_PAGE}: the Cyclometric pulse entry, which holds only a corporate event, carries "
                    f"{'no' if not got else 'both'} Talk or Implement mark (exactly one wanted): "
                    f"{' '.join(plain.split())[:300]}")
    if THREAT.search(plain) or re.search(r'class="dot\b', art):
        errs.append(f"{EX_PAGE}: the Cyclometric pulse entry carries a threat score, though a corporate event is "
                    "never scored")
    return errs, got


def example_profile(root):
    text = h.read(root, EX_PROFILE)
    errs, got = [], set()
    wc = re.search(r"(?ms)^##\s+🔄\s*What changed\s*$(.*?)(?=^##\s|\Z)", text)
    if not wc:
        raise h.Fail(f"{EX_PROFILE}: no What changed section")
    items = [i for i in re.split(r"(?m)^###\s+", wc.group(1))[1:] if re.search(r"partnership", i, re.I)]
    if not items:
        errs.append(f"{EX_PROFILE}: What changed has no item for the retail partnership")
    else:
        v = values(items[0])
        got |= v
        if len(v) != 1:
            errs.append(f"{EX_PROFILE}: the What changed item for the retail partnership (a corporate event) carries "
                        f"{'no' if not v else 'both'} Talk or Implement (its Talk/Implement part): "
                        f"{' '.join(items[0].split())[:300]}")
    sh = re.search(r"(?ms)^##\s+.*Signal history\s*$(.*?)(?=^##\s|\Z)", text)
    if not sh:
        raise h.Fail(f"{EX_PROFILE}: no Signal history section")
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in sh.group(1).splitlines()
            if l.strip().startswith("|")]
    if not rows:
        raise h.Fail(f"{EX_PROFILE}: no Signal history table")
    head = rows[0]
    col = [i for i, c in enumerate(head) if re.fullmatch(r"Talk\s*/\s*Implement|Grade", c, re.I)]
    if not col:
        errs.append(f"{EX_PROFILE}: the Signal history table has no Talk/Implement column: {head}")
        return errs, got
    hits = [r for r in rows[1:] if r and r[0] == "2026-11-26"]
    if not hits:
        errs.append(f"{EX_PROFILE}: the Signal history has no row dated 2026-11-26 (the retail partnership)")
        return errs, got
    cell = hits[0][col[0]] if col[0] < len(hits[0]) else ""
    v = values(cell)
    got |= v
    if len(v) != 1:
        errs.append(f"{EX_PROFILE}: the Signal history row of 2026-11-26 (the retail partnership) has its "
                    f"Talk/Implement cell {'empty' if not cell else repr(cell)}")
    return errs, got


def run(root, scratch):
    errs = write_plan(root) + sheet_score(root) + template_pulse(root) + resolve_before_research(root)
    marks = {}
    for name, fn in ((EX_DIGEST, example_digest), (EX_PAGE, example_page), (EX_PROFILE, example_profile)):
        try:
            e, got = fn(root)
        except h.Fail as x:
            e, got = [str(x)], set()
        errs += e
        marks[name] = got
    seen = {frozenset(v) for v in marks.values() if len(v) == 1}
    if len(seen) > 1:
        errs.append("the Groundline examples do not give the Cyclometric partnership the same mark: "
                    + ", ".join(f"{k}: {'/'.join(sorted(v))}" for k, v in marks.items()))
    return errs


if __name__ == "__main__":
    h.main(run)
