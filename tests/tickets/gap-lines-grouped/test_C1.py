"""C1: gap lines that share their opening word and their reason inside one
block are written once, in the grouped form
"<Opening word>, <reason>: <A>, <B>, <C>.", and the stored check takes it.

A grouped example is text matching
"<gap word>, <reason>: <name>, <name>[, <name>...]." (two or more names, one
final period; names may be placeholders such as <theme>).
Asserts:
 1. templates/digest-template-structure.md: its Gap line paragraph (the
    paragraph opening with "**Gap line.**", up to the next paragraph
    opening with a bold title ending in a period, or the next heading) holds a grouped example and
    names the reason ("reason").
 2. rules/language-guidelines.md: its Gap lines section (the heading
    holding "Gap lines" up to the next heading) holds a grouped example and
    names the reason ("reason").
 3. docs/design-system.md: a line naming a gap ("gap", any case) holds a
    grouped example.
 4. The stored check takes the grouped form: the weekly example
    (docs/examples/groundline-weekly-digest.md) with the grey line
    "*Not scanned, no web search this run: Brandsure, Sorrel.*" added at the
    end of its Regulation watch section passes `digest_check.py payload`;
    the same copy with the colon dropped
    ("*Not scanned, no web search this run, Brandsure and Sorrel.*") still
    fails it.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

GOOD = "*Not scanned, no web search this run: Brandsure, Sorrel.*"
BAD = "*Not scanned, no web search this run, Brandsure and Sorrel.*"


def paragraph(text, opener):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.strip().startswith(opener):
            out = [l]
            for m in lines[i + 1:]:
                if re.match(r"\*\*[^*]+\.\*\*", m.strip()) or m.startswith("#"):
                    break
                out.append(m)
            return "\n".join(out)
    return None


def section(text, phrase):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if re.match(r"#{1,6}\s", l) and phrase.lower() in l.lower():
            out = []
            for m in lines[i + 1:]:
                if re.match(r"#{1,6}\s", m):
                    break
                out.append(m)
            return "\n".join(out)
    return None


def docs_part(root):
    errors = []
    st = paragraph(h.read(root, h.STRUCTURE), "**Gap line.**")
    if st is None:
        errors.append(f"{h.STRUCTURE} has no '**Gap line.**' paragraph")
    else:
        if not h.GROUPED_EXAMPLE.search(st):
            errors.append(f"{h.STRUCTURE}: the Gap line paragraph shows no grouped gap line "
                          "('<Word>, <reason>: <A>, <B>.')")
        if not re.search(r"\breason\b", st, re.I):
            errors.append(f"{h.STRUCTURE}: the Gap line paragraph does not say that lines sharing a reason are grouped")
    lg = section(h.read(root, h.LANGUAGE), "Gap lines")
    if lg is None:
        errors.append(f"{h.LANGUAGE} has no Gap lines section")
    else:
        if not h.GROUPED_EXAMPLE.search(lg):
            errors.append(f"{h.LANGUAGE}: the Gap lines section shows no grouped gap line ('<Word>, <reason>: <A>, <B>.')")
        if not re.search(r"\breason\b", lg, re.I):
            errors.append(f"{h.LANGUAGE}: the Gap lines section does not say that lines sharing a reason are grouped")
    ds = h.read(root, h.DESIGN).splitlines()
    if not any(re.search(r"gap", l, re.I) and h.GROUPED_EXAMPLE.search(l) for l in ds):
        errors.append(f"{h.DESIGN}: no line naming the gap line shows its grouped form ('<Word>, <reason>: <A>, <B>.')")
    return errors


def insert_in_regulation(md, line):
    lines = md.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("## ") and "regulation watch" in l.lower()), None)
    if start is None:
        raise h.Fail(f"{h.WEEKLY_MD} has no Regulation watch section to plant a line in")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ") or lines[i].strip() == "---"),
               len(lines))
    last = max(i for i in range(start, end) if lines[i].strip())
    return "\n".join(lines[:last + 1] + ["", line] + lines[last + 1:]) + "\n"


def payload_part(root):
    errors = []
    md = h.read(root, h.WEEKLY_MD)
    ok, out = h.payload(root, h.path(root, h.WEEKLY_MD))
    if not ok:
        return [f"digest_check.py payload fails on the unmodified {h.WEEKLY_MD}:\n" + h.short(out, 400)]
    with h.Scratch() as s:
        ok, out = h.payload(root, s.write("grouped.md", insert_in_regulation(md, GOOD)))
        if not ok:
            errors.append(f"digest_check.py payload rejects the grouped gap line {GOOD}:\n" + h.short(out, 400))
        ok, out = h.payload(root, s.write("nocolon.md", insert_in_regulation(md, BAD)))
        if ok:
            errors.append(f"digest_check.py payload takes {BAD}, a gap line with no colon; it must fail")
    return errors


def run(root):
    errors = docs_part(root)
    try:
        errors += payload_part(root)
    except h.Fail as e:
        errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
