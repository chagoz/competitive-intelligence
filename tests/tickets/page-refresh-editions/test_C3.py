"""C3: a refreshed page goes live only when every view reads word for word as
before; otherwise the old page stays and the next run tries again.

Asserts:
 1. Control. On a temp copy of <pr_root> (.git left out), VERSION raised by
    one (N+1) and templates/page-kit/upgrades.py given an entry N+1 whose
    function adds an attribute (data-planted-step) to a view's first <p>,
    words unchanged: the copy's refresh-page.py on the kit 2 digest page
    exits 0 with REFRESHED, the page it writes carries
    data-planted-step="N+1" (the step was applied) and every kept view
    reads word for word as before.
 2. Words changed. The same, but the entry N+1's function puts the word
    "Planted" before the first words of a view's first <p>: refresh-page.py
    exits 1, prints a line starting KEPT with a reason, writes no out.html
    and leaves the old page byte for byte. Run again (the next run): the
    same answer.
 3. Cannot refresh. On <pr_root> itself, refresh-page.py exits 1 with KEPT,
    writes nothing and leaves the old page as it is for the cobalt-strip
    page from before the design system (fixtures/old-pages/
    profiles-page-cobalt.html) and for a profiles page
    (fixtures/old-pages/profiles-page.html, rebuilt by render-profiles.py
    instead).
 4. rules/operating-rules.md section 11 and skills/weekly-digest/SKILL.md
    each hold a paragraph that names refresh-page.py and keeps the old page
    ("old page") with the reason in the run record ("run record").
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

MARK_STEP = '''
def _planted_mark(view):
    import re as _re
    return _re.sub(r"<p\\b", '<p data-planted-step="%d"', view, count=1)
'''

WORD_STEP = '''
def _planted_words(view):
    import re as _re
    return _re.sub(r"(<p\\b[^>]*>)(\\s*[^<\\s])", lambda m: m.group(1) + "Planted " + m.group(2).lstrip(), view, count=1)
'''

WANTS = [
    ("the old page kept", r"(?i)\bold page\b"),
    ("the run record", r"(?i)\brun record\b"),
]


def planted_copy(root, s, name, body, func):
    copy = h.copy_repo(root, os.path.join(s.dir, name))
    n = h.kit_version(copy) + 1
    h.add_upgrade(copy, n, body % n if "%d" in body else body, func)
    h.raise_version(copy, n)
    return copy, n


def control_part(root):
    errors = []
    with h.Scratch() as s:
        copy, n = planted_copy(root, s, "pr-mark", MARK_STEP, "_planted_mark")
        work = os.path.join(s.dir, "digest.html")
        shutil.copy(h.DIGEST_KIT2, work)
        out = os.path.join(s.dir, "new.html")
        code, txt = h.refresh(copy, work, out)
        if code != 0 or not h.first_line(txt, "REFRESHED") or not os.path.isfile(out):
            return [f"with an upgrade step {n} that keeps every word, refresh-page.py on the kit 2 digest page exits "
                    f"{code} with no REFRESHED page: {h.short(txt, 400)}"]
        page = h.read_file(out)
        if f'data-planted-step="{n}"' not in page:
            errors.append(f"refresh-page.py did not apply upgrade step {n} (no data-planted-step=\"{n}\" on the page)")
        old_views = {v.get("data-view"): h.text_of(v) for v in h.views(h.tree(h.read_file(h.DIGEST_KIT2)))
                     if v.get("data-view") != "home"}
        new_views = {v.get("data-view"): h.text_of(v) for v in h.views(h.tree(page))}
        for k, t in old_views.items():
            if new_views.get(k) != t:
                errors.append(f"with a word-keeping upgrade step, view {k} does not read as before")
    return errors


def words_part(root):
    errors = []
    with h.Scratch() as s:
        copy, n = planted_copy(root, s, "pr-words", WORD_STEP, "_planted_words")
        work = os.path.join(s.dir, "digest.html")
        shutil.copy(h.DIGEST_KIT2, work)
        before = open(work, "rb").read()
        out = os.path.join(s.dir, "new.html")
        for run_no in ("first", "next"):
            code, txt = h.refresh(copy, work, out)
            errors += h.kept_errors(f"the kit 2 digest page with an upgrade step {n} that changes a word ({run_no} run)",
                                    before, work, out, code, txt)
            if os.path.exists(out):
                os.remove(out)
    return errors


def refused_part(root):
    errors = []
    with h.Scratch() as s:
        for src, label in ((h.COBALT, "the cobalt-strip page from before the design system"),
                           (h.PROFILES, "a profiles page")):
            work = os.path.join(s.dir, os.path.basename(src))
            shutil.copy(src, work)
            before = open(work, "rb").read()
            out = os.path.join(s.dir, "new-" + os.path.basename(src))
            code, txt = h.refresh(root, work, out)
            errors += h.kept_errors(label, before, work, out, code, txt)
    return errors


def rules_part(root):
    errors = []
    for where, text in h.rules_texts(root):
        errors += h.rule_errors(where, text, WANTS)
    return errors


def run(root):
    errors = []
    for part in (control_part, words_part, refused_part, rules_part):
        try:
            errors += part(root)
        except h.Fail as e:
            errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
