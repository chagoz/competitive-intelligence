"""C3: the home and the footer's author, version and date are not typed into
the page; the page's script reads them from the edition views.

Read: docs/examples/groundline-digest-page.html, its title in
docs/examples/groundline-weekly-digest.md, and templates/page-kit/kit.js.
- Outside the edition views' own attributes (see harness.py for edition
  views), the stored page holds no "By a run with the operator" and no
  "By a scheduled run" (any case, spaces collapsed), in text or in any
  attribute value. Script and style contents and HTML comments are not read.
- Outside the edition views' own attributes, no text and no attribute value
  holds a version (digits.digits.digits, with or without a leading v). SVG
  geometry attributes (d, viewBox, points, transform) are not read.
- Every <footer> on the page holds no date in its stored text: no ISO date
  (2026-11-30) and no day and month ("30 Nov", "30 November").
- The home (the view with data-default, or data-view or id home, hub or
  v-hub; at least one is required) does not hold the stored digest's title
  ("Competitive Intelligence Digest #1") in its stored text: the latest
  edition card and the earlier editions are built when the page opens.
- The page's script and templates/page-kit/kit.js each read data-published,
  data-by and data-version: the attribute name, or dataset.published,
  dataset.by, dataset.version (also dataset['...']).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BY = re.compile(r"\bby\s+a\s+(run\s+with\s+the\s+operator|scheduled\s+run)\b", re.I)
VERSION = re.compile(r"(?<![\w.])v?\d+\.\d+\.\d+\b")
GEOMETRY = {"d", "viewbox", "points", "transform"}
MONTHS = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*"
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}\s+" + MONTHS + r"\b|\b" + MONTHS + r"\s+\d{1,2}\b", re.I)
READS = {
    "data-published": "published",
    "data-by": "by",
    "data-version": "version",
}


def reads(code, attr, key):
    return bool(re.search(re.escape(attr) + r"\b", code)
                or re.search(r"dataset\s*(\.\s*" + key + r"\b|\[\s*['\"]" + key + r"['\"]\s*\])", code))


def run(root):
    raw, doc = h.page(root)
    errors = []
    eds = h.edition_views(doc)
    ed_ids = set(map(id, eds))

    def walk(n):
        for c in n.children:
            if isinstance(c, h.Node):
                if c.tag in ("script", "style"):
                    continue
                if id(c) not in ed_ids:
                    for k, v in c.attrs.items():
                        if BY.search(h.norm(v)):
                            errors.append(f"<{c.tag}> attribute {k} holds a fixed author: {v!r}")
                        if k.lower() not in GEOMETRY and VERSION.search(v):
                            errors.append(f"<{c.tag}> attribute {k} holds a fixed version: {v!r}")
                walk(c)
            else:
                t = h.norm(c)
                m = BY.search(t)
                if m:
                    errors.append(f"the stored page holds a fixed author: {m.group(0)!r} (in {t[:80]!r})")
                m = VERSION.search(t)
                if m:
                    errors.append(f"the stored page holds a fixed version: {m.group(0)!r} (in {t[:80]!r})")

    walk(doc)
    # A phrase split across tags (as "By <b>a scheduled run</b>") is caught on the whole text too.
    if not any("fixed author" in e for e in errors):
        m = BY.search(h.norm(doc.text()))
        if m:
            errors.append(f"the stored page holds a fixed author: {m.group(0)!r}")

    for f in (n for n in doc.iter() if n.tag == "footer"):
        t = h.norm(f.text())
        m = DATE.search(t)
        if m:
            errors.append(f"a <footer> holds a fixed date: {m.group(0)!r} (in {t[:100]!r})")

    homes = h.home_views(doc)
    if not homes:
        errors.append(f"{h.PAGE} has no home view (data-default, or data-view or id home, hub or v-hub)")
    title = h.digest_title(root)
    for home in homes:
        if title.lower() in h.norm(home.text()).lower():
            errors.append(f"the home holds the edition title {title!r} in its stored HTML: the latest edition card "
                          "or the list of editions is typed into the page, not built from the edition views")

    code = h.scripts(doc)
    kit = h.read(root, h.KIT_JS)
    for attr, key in READS.items():
        if not reads(code, attr, key):
            errors.append(f"the page's script does not read {attr}")
        if not reads(kit, attr, key):
            errors.append(f"{h.KIT_JS} does not read {attr}")
    return errors


if __name__ == "__main__":
    h.main(run)
