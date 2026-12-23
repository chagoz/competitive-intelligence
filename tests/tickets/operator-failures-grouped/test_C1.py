"""C1: sources that failed for the same reason share one line in every
operator message that lists failures, naming each source.

A grouped example is text matching "<Label>, <reason>: <A>, <B>[, ...]."
(see harness.py; names may be placeholders). A grouped template line opens
with a failure label, then ", ", the reason, a colon, then the sources.
Asserts:
 1. rules/language-guidelines.md, rule M3 (the paragraph opening with
    "**M3.", up to the next blank line): shows a grouped example, names the
    reason ("reason"), and no longer says "One line each" or "one line per
    source".
 2. skills/competitor-profile-setup/SKILL.md, the placeholder line inside a
    message template that cites M3: no longer says "One line per source",
    says the lines go by reason ("reason"), and a grouped example sits in
    that line or in the prose after its template, up to the next heading.
 3. templates/operator-message-blocks.md, section 2 (Status block): its
    template's Not read line is a grouped template line, and the section
    names the reason.
 4. Every message template (fenced block) in skills/**/*.md and
    templates/operator-message-blocks.md: each line opening with "Not read"
    or "Not reached" has a grouped alternative (alternatives split on " | ",
    "<Label>: none" aside); no line gives one source and its reason on a
    line of its own ("[Source]: [the reason ...]").
 5. No file under rules/, skills/ or templates/ says "one line per source".
Exit 0 pass, 1 fail.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

PER_SOURCE = re.compile(r"one line (?:per|for each|each) (?:unread |failed )?source\b(?! type)", re.I)
SOURCE_LINE = re.compile(r"^\s*\[[^\]]*\bsource\b[^\]]*\]:\s*\[[^\]]*\breason\b", re.I)


def m3_part(root):
    errors = []
    lines = h.read(root, h.LANGUAGE).splitlines()
    start = next((i for i, l in enumerate(lines) if l.strip().startswith("**M3.")), None)
    if start is None:
        return [f"{h.LANGUAGE} has no rule M3 (a paragraph opening with '**M3.')"]
    para = []
    for l in lines[start:]:
        if not l.strip():
            break
        para.append(l)
    text = "\n".join(para)
    if not h.GROUPED_EXAMPLE.search(text):
        errors.append(f"{h.LANGUAGE}: rule M3 shows no grouped failure line "
                      "('<Label>, <reason>: <A>, <B>.', such as 'Not read, <reason>: <A>, <B>.')")
    if not re.search(r"\breason\b", text, re.I):
        errors.append(f"{h.LANGUAGE}: rule M3 does not say that failures sharing a reason share one line")
    if re.search(r"\bone line each\b", text, re.I) or PER_SOURCE.search(text):
        errors.append(f"{h.LANGUAGE}: rule M3 still asks for one line per failure ('One line each')")
    return errors


def profile_part(root):
    errors = []
    text = h.read(root, h.PROFILE)
    lines = text.splitlines()
    hit = None
    for start, body in h.fences(text):
        for j, l in enumerate(body):
            if re.search(r"\bM3\b", l):
                hit = (start, len(body), l)
                break
        if hit:
            break
    if hit is None:
        return [f"{h.PROFILE}: no message template holds a placeholder line citing M3"]
    start, n, line = hit
    if PER_SOURCE.search(line):
        errors.append(f"{h.PROFILE}: the M3 placeholder still asks for one line per source: {line.strip()[:90]!r}")
    if not re.search(r"\breason\b", line, re.I):
        errors.append(f"{h.PROFILE}: the M3 placeholder does not say that sources sharing a reason share one line")
    after = []
    for l in lines[start + n + 2:]:
        if l.startswith("#"):
            break
        after.append(l)
    if not (h.GROUPED_EXAMPLE.search(line) or h.GROUPED_EXAMPLE.search("\n".join(after))):
        errors.append(f"{h.PROFILE}: no grouped failure line ('Not read, <reason>: <A>, <B>.') in the M3 "
                      "placeholder or in the text after its template")
    return errors


def blocks_part(root):
    errors = []
    lines = h.read(root, h.BLOCKS).splitlines()
    start = next((i for i, l in enumerate(lines) if re.match(r"##\s+2\b", l)), None)
    if start is None:
        return [f"{h.BLOCKS} has no section 2 (Status block)"]
    end = next((i for i in range(start + 1, len(lines)) if re.match(r"##\s", lines[i])), len(lines))
    sec = "\n".join(lines[start + 1:end])
    nr = [l for _, body in h.fences(sec) for l in body if re.match(r"^\W*Not read\b", l.strip())]
    if not nr:
        errors.append(f"{h.BLOCKS}: the status block template has no Not read line")
    elif not any(h.GROUPED_TEMPLATE.match(f.strip()) for l in nr for f in l.split(" | ")):
        errors.append(f"{h.BLOCKS}: the status block's Not read line is not grouped by reason "
                      f"('Not read, [reason]: [sources]'): {nr[0].strip()[:90]!r}")
    if not re.search(r"\breason\b", sec, re.I):
        errors.append(f"{h.BLOCKS}: the status block section does not say that failures sharing a reason share one line")
    return errors


def templates_part(root):
    errors = []
    files = sorted(glob.glob(os.path.join(root, "skills", "**", "*.md"), recursive=True))
    files.append(h.path(root, h.BLOCKS))
    for f in files:
        rel = os.path.relpath(f, root)
        text = h.read(root, rel)
        for _, body in h.fences(text):
            for l in body:
                s = l.strip()
                if re.match(r"^\W*(?:Not read|Not reached)\b", s):
                    frags = [x.strip() for x in s.split(" | ")]
                    frags = [x for x in frags if not re.match(r"^\W*" + h.LABEL + r":\s*none\b", x, re.I)]
                    if frags and not any(h.GROUPED_TEMPLATE.match(x) for x in frags):
                        errors.append(f"{rel}: a failure line in a message template is not grouped by reason "
                                      f"('<Label>, [reason]: [sources]'): {s[:90]!r}")
                if SOURCE_LINE.match(s):
                    errors.append(f"{rel}: a message template gives one source and its reason a line of its own: {s[:90]!r}")
    return errors


def phrase_part(root):
    errors = []
    for d in ("rules", "skills", "templates"):
        for f in sorted(glob.glob(os.path.join(root, d, "**", "*.md"), recursive=True)):
            rel = os.path.relpath(f, root)
            for i, l in enumerate(h.read(root, rel).splitlines(), 1):
                m = PER_SOURCE.search(l)
                if m:
                    errors.append(f"{rel}:{i} still says '{m.group(0)}'")
    return errors


def run(root):
    return m3_part(root) + profile_part(root) + blocks_part(root) + templates_part(root) + phrase_part(root)


if __name__ == "__main__":
    h.main(run)
