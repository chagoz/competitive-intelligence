"""C1: before writing to a Claude page, a run checks which page kit built it;
an older or unknown page is rebuilt whole in the current kit, at the same
address, with no operator message.

Asserts:
 1. templates/page-kit/VERSION holds one whole number, 2 or more.
 2. A page freshly built by `scripts/page-kit.py page` carries
    <meta name="ci-page-kit" content="N"> in its head, N being VERSION, and
    `scripts/page-version.py` on it prints `CURRENT N` and exits 0.
 3. page-version.py prints `OLD unknown` and exits 1 on
    fixtures/old-page/profiles-page-cobalt.html (no meta, a .strip header,
    --cobalt), and on the fresh page with its meta removed.
 4. page-version.py prints `OLD N-1` and exits 1 on the fresh page with its
    meta set to N-1 (a lower number).
 5. page-version.py exits 2 on a file that does not exist.
 6. The rule is written in rules/operating-rules.md section 11 and in
    templates/read-layer-adapters.md: in each, one paragraph (a run of
    non-blank lines) names page-version.py, says "before", names an
    insertion ("insert") and a republish ("republish"), says the page is
    rebuilt ("rebuild" or "rebuilt"), at the "same address", and that the
    operator gets no message (see NO_MESSAGE).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BODY = ('<div class="page cq" data-address="[page address]"><div class="wrap">'
        '<p class="eyebrow">Competitors</p><h1 class="pt">Groundline competitors</h1></div></div>')

NO_MESSAGE = re.compile(
    r"(?i)\bno (?:operator )?message\b|\bno message to the operator\b|\bwithout (?:a |any )?(?:message|telling|asking)\b"
    r"|\bnever (?:tells|asks|messages)\b|\bdoes not (?:tell|ask|message)\b|\bnothing is (?:said|sent) to the operator\b"
    r"|\bsilently\b")


def verdict_errors(label, got, want_code, want):
    code, out, v = got
    errs = []
    if v != want:
        errs.append(f"page-version.py on {label} prints {v and ' '.join(v)!r}, not '{' '.join(want)}': {h.short(out, 300)}")
    if code != want_code:
        errs.append(f"page-version.py on {label} exits {code}, not {want_code}")
    return errs


def rule_errors(where, text):
    errs = []
    paras = h.rules_block(text, "page-version.py")
    if not paras:
        return [f"{where} does not name page-version.py"]
    wants = [
        ("before", r"(?i)\bbefore\b"),
        ("an insertion", r"(?i)\binsert"),
        ("a republish", r"(?i)\brepublish"),
        ("a rebuild", r"(?i)\brebuil(?:d|t|ds)\b"),
        ("the same address", r"(?i)\bsame address\b"),
        ("no operator message", NO_MESSAGE),
    ]
    best = None
    for p in paras:
        missing = [name for name, rx in wants if not re.search(rx, p)]
        if best is None or len(missing) < len(best):
            best = missing
    if best:
        errs.append(f"{where}: no paragraph naming page-version.py also says " + ", ".join(best))
    return errs


def page_part(root):
    errors = []
    n = h.kit_version(root)
    if n < 2:
        errors.append(f"{h.VERSION} holds {n}; it starts at 2 (pages before it count as 1)")
    with h.Scratch() as s:
        fresh = h.build_page(root, s, BODY)
        page = h.read_file(fresh)
        mv = h.meta_version(page)
        if mv != str(n):
            errors.append(f"a page built by page-kit.py carries ci-page-kit meta {mv!r} in its head, not {n!r}")
        errors += verdict_errors("a page freshly built by page-kit.py", h.page_version(root, fresh), 0, ("CURRENT", str(n)))
        errors += verdict_errors("the old cobalt-strip page", h.page_version(root, h.OLD_PAGE), 1, ("OLD", "unknown"))
        if mv is not None:
            nometa = s.write("no-meta.html", h.META.sub("", page))
            errors += verdict_errors("a built page with its meta removed", h.page_version(root, nometa), 1, ("OLD", "unknown"))
            if n >= 2:
                lower = s.write("lower.html", h.set_meta(page, str(n - 1)))
                errors += verdict_errors(f"a page whose meta says {n - 1}", h.page_version(root, lower), 1, ("OLD", str(n - 1)))
        code, out, _ = h.page_version(root, os.path.join(s.dir, "not-there.html"))
        if code != 2:
            errors.append(f"page-version.py on a missing file exits {code}, not 2: {h.short(out, 200)}")
    return errors


def rules_part(root):
    errors = []
    s11 = h.section_of(h.read(root, h.RULES), 11)
    if s11 is None:
        errors.append(f"{h.RULES} has no section 11")
    else:
        errors += rule_errors(f"{h.RULES} section 11", s11)
    errors += rule_errors(h.ADAPTERS, h.read(root, h.ADAPTERS))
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
