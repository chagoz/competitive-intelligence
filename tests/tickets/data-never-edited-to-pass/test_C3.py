"""C3: the skills say a failed page check is fixed on the page or in the
check, never by editing the operator's data. When the page is faithful and
the check still fails, the run keeps the data, publishes, and records the
failing line in the run record.

A text test over three files in <pr_root>:
  skills/weekly-digest/SKILL.md (the publishing step that runs parity),
  skills/monthly-reality-check/SKILL.md (its publishing step 4),
  rules/operating-rules.md (the profile publication paragraph).
In each, some parity paragraph must state both rules (see criteria.md,
Reading chosen). A parity paragraph is a paragraph (lines up to a blank
line) that mentions "parity", together with the indented lines and
sub-bullets under it, up to the next unindented line after a blank line,
the next numbered item, bullet or heading; fenced code is left out. Matching is case-insensitive;
markdown emphasis and backticks are ignored. Sentences end at ". ", "! "
or "? " (or a line end).
 A. Never edit the data to pass: one sentence holding a negation (never,
    not, no), an edit word (edit, change, rewrite, alter, modify, touch, in
    any form), the data (data, source file, profile file, stored file or
    source) and a pass (pass, passes, clear, satisfy, in any form).
 B. A faithful page that still fails: a run of at most three consecutive
    sentences, the first holding "faithful" (or "faithfully"), that
    together hold a fail (fail, fails, failing), a keep (keep, keeps, kept)
    with the data (data, source file, profile file or source), a publish
    (publish, publishes, published), "run record" and "line".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FILES = ["skills/weekly-digest/SKILL.md", "skills/monthly-reality-check/SKILL.md", "rules/operating-rules.md"]

NEG = r"\b(?:never|not|no)\b"
EDIT = r"\b(?:edit\w*|chang\w*|rewr[io]t\w*|alter\w*|modif\w*|touch\w*)\b"
DATA = r"\b(?:data|source files?|profile files?|stored files?|sources?)\b"
PASS = r"\b(?:pass\w*|clear\w*|satisf\w*)\b"
FAITH = r"\bfaithful\w*\b"
FAILW = r"\bfail\w*\b"
KEEP = r"\b(?:keep\w*|kept)\b"
PUB = r"\bpublish\w*\b"
REC = r"\brun records?\b"
LINE = r"\blines?\b"


def paragraphs(text):
    """Each parity paragraph with its indented continuation. Fenced code is left out."""
    ls = re.sub(r"(?ms)^\s*```.*?^\s*```[^\n]*$", "", text).splitlines()
    out, i = [], 0
    while i < len(ls):
        if not ls[i].strip():
            i += 1
            continue
        j = i + 1
        while j < len(ls) and ls[j].strip() and (ls[j][:1].isspace() or not re.match(r"(?:\d+\.\s|[-*]\s|#)", ls[j])):
            j += 1
        # indented lines and sub-bullets under it, across blank lines
        k = j
        while k < len(ls):
            if not ls[k].strip():
                k += 1
                continue
            if ls[k][:1].isspace():
                j = k + 1
                while j < len(ls) and ls[j].strip() and ls[j][:1].isspace():
                    j += 1
                k = j
                continue
            break
        block = "\n".join(ls[i:j])
        if re.search(r"(?i)\bparity\b", block):
            out.append(block)
        i = j
    return out


def sentences(block):
    x = re.sub(r"[*_`]", "", block)
    parts = re.split(r"(?<=[.!?])\s+|\n+", x)
    return [" ".join(p.split()).lower() for p in parts if p.strip()]


def has_a(ss):
    return any(re.search(NEG, s) and re.search(EDIT, s) and re.search(DATA, s) and re.search(PASS, s) for s in ss)


def has_b(ss):
    for n, s in enumerate(ss):
        if not re.search(FAITH, s):
            continue
        w = " ".join(ss[n:n + 3])
        if all(re.search(p, w) for p in (FAILW, KEEP, DATA, PUB, REC, LINE)):
            return True
    return False


def run(root):
    errors = []
    for rel in FILES:
        paras = paragraphs(h.read(root, rel))
        if not paras:
            errors.append(f"{rel}: no paragraph mentions parity")
            continue
        ss = [sentences(p) for p in paras]
        if not any(has_a(x) for x in ss):
            errors.append(f"{rel}: no parity paragraph says the operator's data (the source file) is never edited "
                          "to make the check pass (one sentence: never/not, edit/change, data/source file, pass)")
        if not any(has_b(x) for x in ss):
            errors.append(f"{rel}: no parity paragraph says that when the page is faithful and the check still "
                          "fails, the run keeps the data, publishes, and records the failing line in the run record "
                          "(from a sentence with 'faithful', within three sentences: fail, keep, data/source, "
                          "publish, run record, line)")
    return errors


if __name__ == "__main__":
    h.main(run)
