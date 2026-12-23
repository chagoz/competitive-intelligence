"""C1: a run that finds the digest page built with an older page kit gives it
the current design at the same address, keeping every edition on it
(archived ones included), with no message to the operator.

Asserts:
 1. `scripts/refresh-page.py <old page> <out.html>` on a copy of
    fixtures/old-pages/digest-page-kit2.html (kit meta 2, the kit 2 styles
    and script plus an old rule and line, the older header, a flash, a
    monthly and two weekly editions, one of them archived) exits 0, prints a
    line starting REFRESHED and writes out.html, where:
    - the head's ci-page-kit meta is templates/page-kit/VERSION;
    - the styles hold templates/page-kit/kit.css and the script
      templates/page-kit/kit.js (whitespace aside), and neither old mark
      (.ci-kit2-band, ciKit2) is left anywhere on the page;
    - data-address is the old page's (the invented digest page address);
    - every view but home is kept: same keys, same data-kind,
      data-published, data-by, data-version, same order, each inside
      <div id="editions">, and each reads word for word as before (visible
      text: scripts and styles left out, whitespace collapsed);
    - the home view is the current one of
      docs/examples/groundline-digest-page.html (same tags, attributes and
      words: an empty data-home);
    - the header (div.hdr) is the current digest header of that example
      page (tags, attributes and words; link addresses aside), and each
      header link that held a real address (Competitors) or a placeholder
      (Stories) on the old page holds it still.
 2. The same on digest-page-no-meta.html (kit-built, no meta: kit 1).
 3. refresh-page.py on the page it wrote: exit 0, a line starting CURRENT,
    nothing written.
 4. refresh-page.py on a file that does not exist: exit 2.
 5. rules/operating-rules.md section 11 and skills/weekly-digest/SKILL.md
    each hold a paragraph that names refresh-page.py, the digest page
    ("digest"), and says the operator gets no message (see h.NO_MESSAGE,
    and "operator"); section 11 no longer says output pages are "not
    rebuilt yet".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

WANTS = [
    ("the digest page", r"(?i)\bdigest\b"),
    ("the operator", r"(?i)\boperator\b"),
    ("no message to the operator", h.NO_MESSAGE),
]


def page_part(root):
    errors = []
    with h.Scratch() as s:
        for src, label in ((h.DIGEST_KIT2, "the kit 2 digest page"), (h.DIGEST_NO_META, "the digest page with no kit meta")):
            errs, out = h.refresh_old(root, "digest", src, s.dir, label)
            errors += errs
            if out and src == h.DIGEST_KIT2:
                errors += h.current_errors(root, "the digest page it refreshed", out, s.dir)
        code, txt = h.refresh(root, os.path.join(s.dir, "not-there.html"), os.path.join(s.dir, "x.html"))
        if code != 2:
            errors.append(f"refresh-page.py on a missing file exits {code}, not 2: {h.short(txt, 200)}")
    return errors


def rules_part(root):
    errors = []
    for where, text in h.rules_texts(root):
        errors += h.rule_errors(where, text, WANTS)
        if where.startswith(h.RULES) and re.search(r"(?i)output pages[^.]*not rebuilt yet", text):
            errors.append(f"{where} still says output pages are not rebuilt yet")
    return errors


def run(root):
    errors = []
    for part in (page_part, rules_part):
        try:
            errors += part(root)
        except h.Fail as e:
            errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
