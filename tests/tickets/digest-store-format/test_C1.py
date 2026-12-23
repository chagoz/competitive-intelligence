"""C1: no document under docs/ (docs/history.md excepted; CHANGELOG.md is
not under docs/) shows a person's signature stamp.

A stamp is either:
- a name joined to Claude with "x" or the multiplication sign, such as
  "[Your name] x Claude" or "Someone x Claude", or
- "Prepared by" written as a line's own words, not quoted: an occurrence
  inside quotes or backticks ("Prepared by", `Prepared by`) is a rule that
  names the stamp, not a stamp, and is allowed.
Every .md, .html and .txt file under docs/ is read, examples included.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

X_CLAUDE = re.compile(r"(?:\]|[A-Za-z0-9.])\s+[x×]\s+Claude\b")
PREPARED = re.compile(r"Prepared by", re.I)
QUOTES = "\"'`“”‘’"


def run(root):
    errors = []
    docs = os.path.join(root, "docs")
    if not os.path.isdir(docs):
        raise h.Fail("the repo has no docs/ folder")
    for d, _, fs in os.walk(docs):
        for f in sorted(fs):
            if not f.lower().endswith((".md", ".html", ".htm", ".txt")):
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if rel == "docs/history.md":
                continue
            text = h.read(root, rel)
            for i, line in enumerate(text.splitlines(), 1):
                if X_CLAUDE.search(line) or "[Your name]" in line:
                    errors.append(f"{rel}:{i}: signature stamp: {line.strip()[:80]}")
                    continue
                for m in PREPARED.finditer(line):
                    before = line[m.start() - 1] if m.start() > 0 else ""
                    after = line[m.end()] if m.end() < len(line) else ""
                    if before in QUOTES or after in QUOTES:
                        continue
                    errors.append(f"{rel}:{i}: 'Prepared by' stamp: {line.strip()[:80]}")
                    break
    return errors


if __name__ == "__main__":
    h.main(run)
