"""C2: check-pages rule R8, no phrase of language-guidelines.md's Never on a page table on a page.

Run: python3 -I -B tests/tickets/stories-counts-match/test_C2.py <pr_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

WANTED = ("Signal history row", "Story cell", "Evidence Registry")
SENTENCE = "No Signal history row carries this story in its Story cell."
LOWER = "Its steps come from the evidence registry."


def r8_lines(out):
    """The lines that name rule R8: starting with it, or after the 'FAIL <page>: ' prefix."""
    return [l.strip() for l in (out or "").splitlines() if re.search(r"(?:^|:\s)R8\b", l.strip())]


def with_paragraph(page, sentence):
    """The page with <p>sentence</p> added just inside its first story view (a data-view other than home)."""
    m = re.search(r'<(div|section)\b[^>]*\bdata-view="(?!home")[a-z0-9-]+"[^>]*>', page)
    if not m:
        raise h.Fail(f"{h.EXAMPLES['stories']} has no story view (an element with a data-view other than home)")
    return page[:m.end()] + f"<p>{sentence}</p>" + page[m.end():]


def run(root, scratch):
    errs = []
    rows = h.guideline_table(root, "Never on a page")
    if rows is None:
        errs.append(f"{h.GUIDELINES} has no '### Never on a page' heading")
    else:
        have = {p.lower() for p, _, _ in rows}
        missing = [w for w in WANTED if w.lower() not in have]
        if missing:
            errs.append(f"{h.GUIDELINES}, Never on a page: no row (| `phrase` | kind | Write instead |) for "
                        + ", ".join(missing))

    stories = h.read(root, h.EXAMPLES["stories"])
    cases = (("the sentence as a run wrote it", SENTENCE, ("Signal history row", "Story cell")),
             ("a lower-case phrase", LOWER, ("Evidence Registry",)))
    for i, (label, sentence, quoted) in enumerate(cases):
        page = os.path.join(scratch, f"stories-with-phrase-{i}.html")
        with open(page, "w", encoding="utf-8") as f:
            f.write(with_paragraph(stories, sentence))
        code, out = h.check_pages(root, page)
        lines = r8_lines(out)
        if not lines:
            errs.append(f"the Stories page with '{sentence}' in a story view gives no R8 line: {h.short(out, 500)}")
        elif not any(q.lower() in l.lower() for l in lines for q in quoted):
            errs.append(f"the Stories page with '{sentence}' ({label}): no R8 line quotes "
                        + " or ".join(f"'{q}'" for q in quoted) + f": {lines[0]}")
        if code == 0:
            errs.append(f"check-pages exits 0 on the Stories page with '{sentence}' in a story view")

    for kind, rel in h.EXAMPLES.items():
        page = os.path.join(scratch, os.path.basename(rel))
        with open(page, "w", encoding="utf-8") as f:
            f.write(h.read(root, rel))
        code, out = h.check_pages(root, page)
        if code is None:
            errs.append(f"check-pages on {rel} timed out")
        lines = r8_lines(out)
        if lines:
            errs.append(f"check-pages on the unchanged {rel} gives an R8 line: {lines[0]}")
    return errs


if __name__ == "__main__":
    h.main(run)
