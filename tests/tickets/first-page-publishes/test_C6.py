"""C6: a published page uses only the page kit's styles and classes. The page
check fails a page that adds its own, and the run then redraws it with the
components.

On 15 Dec a run published a profile view on a Claude page with its own second
<style> block and its own classes (.pf, .pt, .pq, .pa, .pi, .chip, .scroll),
and scripts/check-pages.py passed it. fixtures/foreign-style-profile.html
has that shape, with invented names.

The test does not hold a list of the kit's classes: the build reads them from
the kit (templates/page-kit/kit.css selectors and the classes kit.js writes).
It only asserts what any such rule must do on these pages.

Asserts, with the pull request's scripts/check-pages.py, each page copied to a
temp folder outside <pr_root>:
 1. The fixture fails (exit 1), with a FAIL line naming the added style
    (the word style) or one of the fixture's own classes (pf, pq, pa, pi,
    chip, scroll). Before the check, the fixture's kit (its first <style>
    and its last <script>) is replaced with the pull request's, from
    docs/examples/groundline-profiles-page.html, so a change to the kit
    cannot make the fixture fail for that alone.
 2. The pull request's example profiles page with only the fixture's second
    <style> added before </head> fails, with a FAIL line naming the style.
 3. The fixture with its second <style> removed (its own classes left in the
    markup) fails, with a FAIL line naming one of its own classes.
 4. Every docs/examples/*-page.html of the pull request passes (exit 0).
 5. Section 11 Publishing profiles of rules/operating-rules.md or
    templates/read-layer-adapters.md says, in one sentence, that a page the
    check fails (fail, fails, failed) is redrawn (redraw, redraws, redrawn,
    rebuild, rebuilt) with the components or the kit.
Exit 0 pass, 1 fail.
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FIXTURE = "foreign-style-profile.html"
OWN = ("pf", "pq", "pa", "pi", "chip", "scroll")
OWN_RE = r"(?<![\w-])\.?(" + "|".join(OWN) + r")(?![\w-])"
STYLE_RE = r"(?i)\bstyles?\b|<style"
STYLE_BLOCK = re.compile(r"<style\b[^>]*>.*?</style>", re.S | re.I)
REDRAW = (r"\bfail(s|ed|ing)?\b", r"\b(redraws?|redrawn|redrawing|rebuild|rebuilds|rebuilt)\b",
          r"\b(components?|kit)\b")


def kit_parts(raw):
    styles = list(STYLE_BLOCK.finditer(raw))
    i = raw.rfind("<script>")
    if not styles or i < 0:
        return None, None
    return styles[0].group(0), raw[i:raw.index("</script>", i) + len("</script>")]


def with_pr_kit(fixture, example):
    """The fixture with its first <style> and last <script> taken from the PR's example page."""
    ks, kj = kit_parts(example)
    fs, fj = kit_parts(fixture)
    if not ks or not fs:
        raise h.Fail(f"{h.PROFILES_PAGE} or the fixture has no <style> and <script> to read the kit from")
    out = fixture.replace(fs, ks, 1)
    i = out.rfind(fj)
    return out[:i] + kj + out[i + len(fj):]


def check_pages(root, page_html, name):
    tmp = tempfile.mkdtemp(prefix="fpp-c6-")
    try:
        path = os.path.join(tmp, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(page_html)
        p = subprocess.run([sys.executable, os.path.join(root, "scripts", "check-pages.py"), path],
                           capture_output=True, text=True, timeout=300, cwd=tmp)
        return p.returncode, p.stdout + p.stderr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def fail_lines(out):
    return [l for l in out.splitlines() if l.startswith("FAIL")]


def test(root):
    errors = []
    if not os.path.isfile(os.path.join(root, "scripts", "check-pages.py")):
        raise h.Fail("the pull request has no scripts/check-pages.py")
    example = h.read(root, h.PROFILES_PAGE)
    fixture = with_pr_kit(h.read_fixture(FIXTURE), example)
    styles = STYLE_BLOCK.findall(fixture)
    if len(styles) != 2:
        raise h.Fail(f"the fixture should hold two <style> blocks, it holds {len(styles)}")
    own_style = styles[1]

    code, out = check_pages(root, fixture, "page.html")
    lines = fail_lines(out)
    if code != 1:
        errors.append(f"check-pages.py passes the page with its own <style> and classes (exit {code}): "
                      f"{out.strip().splitlines()[-1] if out.strip() else ''}")
    elif not any(re.search(STYLE_RE, l) or re.search(OWN_RE, l) for l in lines):
        errors.append("check-pages.py fails the page with its own <style> and classes, but no FAIL line names "
                      "the added style or one of its classes (" + ", ".join(OWN) + "): " + " / ".join(lines[:3]))

    i = example.index("</head>")
    code, out = check_pages(root, example[:i] + own_style + example[i:], "page.html")
    lines = fail_lines(out)
    if code != 1:
        errors.append(f"check-pages.py passes {h.PROFILES_PAGE} with a second <style> of its own added (exit {code})")
    elif not any(re.search(STYLE_RE, l) for l in lines):
        errors.append(f"check-pages.py fails {h.PROFILES_PAGE} with a second <style> added, but no FAIL line names "
                      "the style: " + " / ".join(lines[:3]))

    code, out = check_pages(root, fixture.replace(own_style, "", 1), "page.html")
    lines = fail_lines(out)
    if code != 1:
        errors.append(f"check-pages.py passes a page drawn with classes the kit does not have "
                      f"({', '.join(OWN)}) once its own <style> is gone (exit {code})")
    elif not any(re.search(OWN_RE, l) for l in lines):
        errors.append("check-pages.py fails the page drawn with classes the kit does not have, but no FAIL line "
                      "names one of them (" + ", ".join(OWN) + "): " + " / ".join(lines[:3]))

    pages = sorted(glob.glob(os.path.join(root, "docs", "examples", "*-page.html")))
    if not pages:
        errors.append("the pull request has no docs/examples/*-page.html")
    for p in pages:
        rel = os.path.relpath(p, root)
        code, out = check_pages(root, open(p, encoding="utf-8").read(), "page.html")
        if code != 0:
            errors.append(f"check-pages.py fails the kit's own example page {rel} (exit {code}): "
                          + " / ".join(fail_lines(out)[:3]))

    units = h.paragraphs(h.publishing_profiles(root)) + h.paragraphs(h.read(root, h.ADAPTERS))
    if not h.find_sentence(units, *REDRAW):
        errors.append(f"neither {h.RULES} Publishing profiles nor {h.ADAPTERS} says, in one sentence, that a page "
                      "the check fails is redrawn with the components")
    return errors


if __name__ == "__main__":
    h.main(test)
