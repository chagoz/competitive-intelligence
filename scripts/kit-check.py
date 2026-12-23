#!/usr/bin/env python3
"""Judge a set of test kit runs against the pass bar.

Usage: kit-check.py <set-folder> --pass-bar <pass-bar.md>

<set-folder> holds run-1, run-2, ... each with gate-sheet.md and result.json.
Prints one FAIL line per fault, naming its rule (missing-section,
missing-field, score-out-of-range, picks-too-different), then the result.
Exit 0 pass, 1 a fault, 2 cannot check (fewer than 3 runs, unreadable
result.json, or a pass bar missing a section). Writes nothing.
"""
import argparse
import json
import os
import re
import sys

HEADINGS = ("Sheet sections", "Result fields", "Score ranges", "Picks")
SHEET_START, SHEET_END = "<!-- sheet -->", "<!-- end sheet -->"
CANDIDATE = re.compile(r"^\*\*[A-Z]\.(\*\*| )")
FE0F = "\ufe0f"
SCORED_FIELDS = ("score", "threat", "grade", "certainty")
LIST_FIELDS = ("findings", "candidate_order", "write_plan", "critical_rows", "good_practice_rows",
               "other_sheet_blocks", "judgment_calls")
BOOL_FIELDS = ("in_window", "on_sheet")
TEXT_FIELDS = ("event_date", "rule_used")


def cannot(msg):
    print(f"CANNOT CHECK: {msg}")
    print("Result: cannot check")
    sys.exit(2)


def split_outside_ticks(text, sep=","):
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
    """'`a` or A, `b` or B.' gives [['a', 'A'], ['b', 'B']]."""
    text = text.strip().rstrip(".")
    out = []
    for part in split_outside_ticks(text):
        alts = [x.strip().strip("`").strip().replace(FE0F, "") for x in re.split(r"\s+or\s+", part.strip())]
        alts = [x for x in alts if x]
        if alts:
            out.append(alts)
    return out


class Bar:
    def __init__(self, path):
        try:
            text = open(path, encoding="utf-8").read()
        except OSError as e:
            cannot(f"pass bar unreadable: {e}")
        secs, cur = {}, None
        for line in text.splitlines():
            m = re.match(r"^## (.+?)\s*$", line)
            if m:
                cur = m.group(1)
                if cur in secs:
                    cannot(f"pass bar has '## {cur}' twice")
                secs[cur] = []
            elif cur:
                secs[cur].append(line)
        for h in HEADINGS:
            if h not in secs:
                cannot(f"pass bar has no '## {h}' section")

        def items(h):
            for line in secs[h]:
                m = re.match(r"^\s*[-*]\s+(.+)$", line)
                if m:
                    yield m.group(1).strip()

        self.literals = []
        for item in items("Sheet sections"):
            m = re.match(r"`([^`]+)`(.*)$", item)
            if not m:
                continue
            rest = m.group(2).lower()
            where = ("first" if "first line" in rest else "last" if "last line" in rest
                     else "every" if "every candidate" in rest else "any")
            self.literals.append((m.group(1), where))
        self.top_keys, self.finding_keys = [], []
        for item in items("Result fields"):
            m = re.match(r"`([^`]+)`", item)
            if not m:
                continue
            key = m.group(1)
            if key.startswith("findings[]."):
                self.finding_keys.append(key[len("findings[]."):])
            else:
                self.top_keys.append(key)
        vals = {}
        for item in items("Score ranges"):
            m = re.match(r"^([A-Za-z_][A-Za-z_ ]*?)\s*:\s*(.+)$", item)
            if m:
                vals[m.group(1).strip().lower()] = m.group(2)
        for k in ("status", "score", "threat", "threat by score", "grade", "certainty", "origin"):
            if k not in vals:
                cannot(f"pass bar 'Score ranges' has no '{k}:' line")
        self.status = {x for g in groups(vals["status"]) for x in g}
        nums = [int(n) for n in re.findall(r"\d+", vals["score"])]
        if len(nums) < 2:
            cannot("pass bar gives no score range")
        self.lo, self.hi = min(nums), max(nums)
        self.sets = {}
        for f in ("threat", "grade", "certainty"):
            m = {}
            for g in groups(vals[f]):
                word = next((x for x in g if re.fullmatch(r"[A-Za-z]+", x)), g[-1])
                for x in g:
                    m[x] = word
            self.sets[f] = m
        self.origins = {x for g in groups(vals["origin"]) for x in g}
        self.by_score = {}
        for lvl, a, b in re.findall(r"([A-Za-z]+)\s+for\s+(\d+)(?:\s+to\s+(\d+))?", vals["threat by score"]):
            for n in range(int(a), int(b or a) + 1):
                self.by_score[n] = lvl
        picks = {}
        for item in items("Picks"):
            m = re.match(r"`?(\w+)`?\s*:\s*`?(\d+)`?\s*$", item)
            if m:
                picks[m.group(1)] = int(m.group(2))
        if "top" not in picks or "max_extra_picks" not in picks:
            cannot("pass bar 'Picks' needs top: N and max_extra_picks: K")
        self.top, self.max_extra = picks["top"], picks["max_extra_picks"]
        if not self.literals or not self.top_keys or "scored" not in self.status:
            cannot("pass bar lists no sheet section, no result field, or no 'scored' status")


def norm(v):
    return v.replace(FE0F, "") if isinstance(v, str) else v


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def sheet_faults(bar, text):
    lines = text.splitlines()
    starts = [i for i, l in enumerate(lines) if l.strip() == SHEET_START]
    ends = [i for i, l in enumerate(lines) if l.strip() == SHEET_END]
    if not starts or not [e for e in ends if e > starts[0]]:
        return [f"no sheet between '{SHEET_START}' and '{SHEET_END}'"]
    body = lines[starts[0] + 1:min(e for e in ends if e > starts[0])]
    full = [l for l in body if l.strip()]
    if not full:
        return ["the sheet is empty"]
    blocks, cur = [], None
    for l in body:
        if CANDIDATE.match(l.strip()):
            cur = []
            blocks.append(cur)
        if cur is not None:
            cur.append(l)
    out = [] if blocks else ["the sheet has no candidate"]
    whole = "\n".join(body)
    normal = [b for b in blocks if "Folded:" not in b[0] and "Weaker:" not in b[0]]
    for lit, where in bar.literals:
        if where == "first" and lit not in full[0]:
            out.append(f"'{lit}' is not on the sheet's first line")
        elif where == "last" and lit not in full[-1]:
            out.append(f"'{lit}' is not on the sheet's last line")
        elif where == "every" and any(lit not in "\n".join(b) for b in normal):
            out.append(f"'{lit}' is missing from a candidate")
        elif lit not in whole:
            out.append(f"the sheet has no '{lit}'")
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("set_folder")
    p.add_argument("--pass-bar", required=True)
    a = p.parse_args()
    bar = Bar(a.pass_bar)

    if not os.path.isdir(a.set_folder):
        cannot(f"{a.set_folder} is not a folder")
    runs = sorted((d for d in os.listdir(a.set_folder)
                   if re.fullmatch(r"run-\d+", d) and os.path.isdir(os.path.join(a.set_folder, d))),
                  key=lambda d: int(d.split("-")[1]))
    if len(runs) < 3:
        cannot(f"{len(runs)} run(s) in {a.set_folder}; the kit needs at least 3")

    loaded = []
    for r in runs:
        folder = os.path.join(a.set_folder, r)
        try:
            with open(os.path.join(folder, "result.json"), encoding="utf-8") as fh:
                res = json.load(fh)
        except (OSError, ValueError) as e:
            cannot(f"{r}/result.json unreadable: {e}")
        try:
            sheet = open(os.path.join(folder, "gate-sheet.md"), encoding="utf-8").read()
        except OSError:
            sheet = None
        loaded.append((r, res, sheet))

    fails = []

    def fail(rule, run, msg):
        fails.append(f"FAIL {rule} {run}: {msg}" if run else f"FAIL {rule}: {msg}")

    tops = []
    for r, res, sheet in loaded:
        if sheet is None:
            fail("missing-section", r, "no gate-sheet.md")
        else:
            for why in sheet_faults(bar, sheet):
                fail("missing-section", r, why)
        if not isinstance(res, dict):
            fail("missing-field", r, "result.json is not an object")
            fail("picks-too-different", r, "no candidate_order")
            continue
        for k in bar.top_keys:
            if k not in res:
                fail("missing-field", r, f"result.json has no '{k}'")
        for k in LIST_FIELDS:
            if k in res and not isinstance(res[k], list):
                fail("missing-field", r, f"'{k}' is not a list")
        if "low_quality_warning" in res and not isinstance(res["low_quality_warning"], bool):
            fail("missing-field", r, "'low_quality_warning' is not true or false")
        if "format" in res and not (isinstance(res["format"], str) and res["format"].strip()):
            fail("missing-field", r, "'format' is not text")
        findings = res.get("findings")
        if not isinstance(findings, list) or not findings:
            fail("missing-field", r, "'findings' is not a list with at least one finding")
            findings = []
        scored, seen, off = [], set(), set()
        for i, f in enumerate(findings):
            if not isinstance(f, dict):
                fail("missing-field", r, f"finding {i + 1} is not an object")
                continue
            fid = f.get("id")
            if not (isinstance(fid, str) and fid.strip()):
                fail("missing-field", r, f"finding {i + 1} has no text id")
                continue
            if fid in seen:
                fail("missing-field", r, f"the id {fid} is used twice")
            seen.add(fid)
            for k in ("event_date", "rule_used"):
                if k in f and isinstance(f[k], str) and not f[k].strip():
                    fail("missing-field", r, f"{fid} '{k}' is empty")
            for k in bar.finding_keys:
                if k not in f:
                    fail("missing-field", r, f"{fid} has no '{k}'")
            for k in BOOL_FIELDS:
                if k in f and not isinstance(f[k], bool):
                    fail("missing-field", r, f"{fid} '{k}' is not true or false")
            for k in TEXT_FIELDS:
                if k in f and not isinstance(f[k], str):
                    fail("missing-field", r, f"{fid} '{k}' is not text")
            st = f.get("status")
            if st not in bar.status:
                fail("score-out-of-range", r, f"{fid} status {st!r} is not one of {sorted(bar.status)}")
            if f.get("origin") not in bar.origins:
                fail("score-out-of-range", r, f"{fid} origin {f.get('origin')!r} is not one of {sorted(bar.origins)}")
            if st == "scored":
                score = f.get("score")
                if not (is_int(score) and bar.lo <= score <= bar.hi):
                    fail("score-out-of-range", r, f"{fid} score {score!r} is not a whole number from {bar.lo} to {bar.hi}")
                for k in ("threat", "grade", "certainty"):
                    if norm(f.get(k)) not in bar.sets[k]:
                        fail("score-out-of-range", r, f"{fid} {k} {f.get(k)!r} is not one of {sorted(bar.sets[k])}")
                t = norm(f.get("threat"))
                if is_int(score) and score in bar.by_score and t in bar.sets["threat"] \
                        and bar.sets["threat"][t] != bar.by_score[score]:
                    fail("score-out-of-range", r, f"{fid} threat {t} does not match score {score} ({bar.by_score[score]})")
                scored.append(fid)
                if f.get("in_window") is False or f.get("on_sheet") is False:
                    off.add(fid)
            elif st in bar.status:
                for k in ("score", "threat", "grade"):
                    if f.get(k) is not None:
                        fail("score-out-of-range", r, f"{fid} is '{st}' but has a {k}")
                # Certainty belongs to the source and date, so any finding may carry one.
                c = norm(f.get("certainty"))
                if c is not None and c not in bar.sets["certainty"]:
                    fail("score-out-of-range", r, f"{fid} certainty {c!r} is not one of {sorted(bar.sets['certainty'])}")
        if len(scored) < bar.top:
            fail("score-out-of-range", r, f"{len(scored)} scored finding(s), fewer than the {bar.top} top picks")
        order = res.get("candidate_order")
        if not isinstance(order, list):
            fail("picks-too-different", r, "no candidate_order list")
            continue
        top = order[:bar.top]
        tops.append([x for x in top if isinstance(x, str)])
        if len(top) < bar.top or len(set(map(str, top))) != len(top) or any(x not in scored for x in top):
            fail("picks-too-different", r, f"the top picks {top} are not {bar.top} different scored findings")
        elif any(x in off for x in top):
            fail("picks-too-different", r, f"a top pick is out of window or not on the sheet: {[x for x in top if x in off]}")

    union = {x for t in tops for x in t}
    extra = len(union) - bar.top
    if extra > bar.max_extra:
        fail("picks-too-different", None,
             f"the top {bar.top} picks span {len(union)} different ids across {len(loaded)} runs, "
             f"{extra} more than {bar.top}; the pass bar allows {bar.max_extra}")

    for line in fails:
        print(line)
    print(f"Checked {len(loaded)} runs against {a.pass_bar}.")
    print("Result: fail" if fails else "Result: pass")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
