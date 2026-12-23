"""C8: the example page shows the stored example digest as it is now.

Read: docs/examples/groundline-weekly-digest.md and
docs/examples/groundline-digest-page.html. The page text is the text of the
edition views (see harness.py), entities decoded, script and style left out,
spaces collapsed; at least one edition view is required.
- Title: the stored digest's title is its `# ` line holding "Competitive
  Intelligence Digest" (the file's first `# ` line is the sample's own
  heading), markers taken off. Some element inside an edition view has that
  title as its whole text (spaces collapsed).
- "Other competitors" is in the page text, exactly in that case.
- Every opportunity kind line of the stored digest (a grey line in its
  Opportunities section, as "Sales point", "Content angle", "Product
  signal") is in the page text, any case.
- Every Quiet or Unconfirmed row (a grey line under the bold Other
  competitors label that holds " · ") and every gap line of the stored digest (a
  grey line opening with Not scanned, Stopped early, Could not be read, Not
  confirmed or Missing, then a colon) is shown by its words: each word of
  the row (letters, digits, & and apostrophes) is in the page text, any
  case. A month name matches by its first three letters, so "30 Sep 2026"
  shows "30 September 2026". At least one Quiet or Unconfirmed row must be
  found in the stored digest.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

GAP = re.compile(r"^(Not scanned|Stopped early|Could not be read|Not confirmed|Missing):", re.I)
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september",
          "october", "november", "december"]
WORD = re.compile(r"[A-Za-z0-9&'’]+")


def tok(w):
    w = w.lower().replace("’", "'").strip("'")
    for m in MONTHS:
        if len(w) >= 3 and m.startswith(w):
            return m[:3]
    return w


def run(root):
    digest = h.read(root, h.DIGEST)
    _, doc = h.page(root)
    eds = h.edition_views(doc)
    if not eds:
        return [f"{h.PAGE} has no edition view"]
    errors = []
    text = " ".join(h.page_text(e) for e in eds)
    words = {tok(w) for w in WORD.findall(text)}

    title = h.digest_title(root)
    shown = any(h.norm(n.text()) == title for e in eds for n in e.iter())
    if not shown:
        errors.append(f"no edition view on {h.PAGE} has the title {title!r} of {h.DIGEST}")

    if "Other competitors" not in text:
        errors.append(f"{h.PAGE} does not show 'Other competitors'")

    kinds = [h.clean_md(l) for l in h.section(digest, "opportunities") if h.is_grey(l)]
    kinds = [k for k in kinds if k and len(k.split()) <= 4]
    if not kinds:
        errors.append(f"{h.DIGEST} has no opportunity kind line in its Opportunities section")
    for k in kinds:
        if k.lower() not in text.lower():
            errors.append(f"{h.PAGE} does not show the opportunity kind {k!r}")

    rows, on = [], False
    for l in digest.splitlines():
        c = h.clean_md(l)
        if re.match(r"^\*\*\s*Other competitors\s*\*\*", l.strip()):
            on = True
            continue
        if on and (re.match(r"^#{1,6}\s", l) or re.fullmatch(r"\s*-{3,}\s*", l)):
            on = False
        if on and h.is_grey(l) and " · " in c:
            rows.append(c)
        elif h.is_grey(l) and GAP.match(c):
            rows.append(c)
    if not any(" · " in r for r in rows):
        errors.append(f"{h.DIGEST} has no Quiet or Unconfirmed row under Other competitors")
    for r in rows:
        missing = [w for w in WORD.findall(r) if tok(w) not in words]
        if missing:
            errors.append(f"{h.PAGE} does not show the stored row {r!r}: missing " + ", ".join(repr(w) for w in missing))
    return errors


if __name__ == "__main__":
    h.main(run)
