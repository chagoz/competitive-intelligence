"""C4 (part a): the pass bar file is committed and says what passes.

Reads tests/kit/pass-bar.md in the PR folder (its headings, backticked
items and 'field: values' lines):
- exactly one each of the four headings '## Sheet sections', '## Result
  fields', '## Score ranges', '## Picks';
- Sheet sections names the markers `<!-- sheet -->` and `<!-- end sheet -->`
  and lists section literals, at least one marked 'on the first line', one
  'on the last line' and one 'on every candidate';
- Result fields lists every top-level key and findings[] key of the
  result.json shape in the interface;
- Score ranges has the lines 'status:' (with `scored` and at least one other
  status), 'score:' 1 to 5, 'threat:' High, Moderate, Low, 'threat by
  score:' High for 4 to 5, Moderate for 3, Low for 1 to 2, 'grade:' Talk,
  Implement, 'certainty:' Confirmed, Reported, Inferred, 'origin:' with at
  least one value, and cites docs/data-contract.md or rules/analysis-rules.md;
- Picks has 'top: 3' and an integer 'max_extra_picks: K'.
Whether it was committed before the first run is the kit's record (C7).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    path = h.pass_bar_path(root)
    text = h.read(path)
    for hd in h.HEADINGS:
        n = len(re.findall(rf"^##\s+{re.escape(hd)}\s*$", text, re.M))
        h.need(n == 1, f"pass bar must have the heading '## {hd}' exactly once, found {n}")
    secs = h.bar_sections(text)

    sheet_text = "\n".join(secs["Sheet sections"])
    for m in (h.SHEET_START, h.SHEET_END):
        h.need(f"`{m}`" in sheet_text, f"'## Sheet sections' does not name the marker `{m}`")
    lits = h.sheet_literals(secs)
    for where, words in (("first", "on the first line"), ("last", "on the last line"),
                         ("every", "on every candidate")):
        h.need(any(w == where for _, w in lits), f"'## Sheet sections' marks no literal '{words}': {lits}")

    top, finding = h.result_keys(secs)
    for k in h.TOP_FIELDS:
        h.need(k in top, f"'## Result fields' does not list the top-level field '{k}'; found {top}")
    for k in h.FINDING_FIELDS:
        h.need(k in finding, f"'## Result fields' does not list 'findings[].{k}'; found findings[] keys {finding}")

    ranges = "\n".join(secs["Score ranges"])
    h.need(re.search(r"docs/data-contract\.md|rules/analysis-rules\.md", ranges),
           "'## Score ranges' does not cite docs/data-contract.md or rules/analysis-rules.md")
    bar = h.Bar(path)  # needs every 'field: values' line
    vals = h.value_lines(secs)
    h.need((bar.score_lo, bar.score_hi) == (1, 5), f"'score:' must be 1 to 5: {vals['score']!r}")
    for f, words in h.KNOWN.items():
        for w in words:
            h.need(w in bar.sets[f].values(), f"'{f}:' does not list '{w}': {vals[f]!r}")
    want = {1: "Low", 2: "Low", 3: "Moderate", 4: "High", 5: "High"}
    h.need(bar.by_score == want, f"'threat by score:' must give {want}, gives {bar.by_score}")

    n, k = h.picks(secs)
    h.need(n == 3, f"'## Picks' must say 'top: 3', says top: {n}")
    h.need(k >= 0, "max_extra_picks must be a whole number")


if __name__ == "__main__":
    h.main(run)
