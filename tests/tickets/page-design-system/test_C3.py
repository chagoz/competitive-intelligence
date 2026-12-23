"""C3: every page has the footer with the plugin version, the license and
the GitHub link.

For every page under docs/ (a digest or edition, a profiles and a stories
page are required; see harness.py), the page shows a footer holding the
plugin version, a link to the LICENSE and a link to the GitHub repo. Two
forms are accepted, item by item:

Typed in: a <footer> whose stored content holds
- a released version (see below), with or without a leading v;
- a link (<a href>) to the LICENSE (href ends in LICENSE, LICENSE.md or
  LICENSE.txt, any case, optionally after a path such as blob/main/);
- a link (<a href>) to https://github.com/chagoz/competitive-intelligence
  (exactly that repo: end of URL or followed by /, #, ?).

Filled at open: a <footer> marked to be filled (it carries a data-foot
attribute, or its stored text is empty), and both the page's own script
(inline <script>, plus any local script file it loads) and
templates/page-kit/kit.js
- name the footer (the text "data-foot" or "footer") and set an href;
- read data-version (the attribute name, dataset.version or
  dataset['version']): the version item then needs the page to carry at
  least one data-version attribute, every one holding a released version;
- hold a string that is the LICENSE link (a literal ending in LICENSE,
  LICENSE.md or LICENSE.txt, as above) for the license item;
- hold the repo URL above as a literal (followed by a quote, /, # or ?)
  for the GitHub item.

A released version is the version in <pr_root>/.claude-plugin/plugin.json
or one of the releases in <pr_root>/CHANGELOG.md (a line opening with the
version in backticks). So a plain version bump leaves a page made at the
previous release passing, while a footer with no version, a made-up one or
one from a later release fails.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

REPO = "https://github.com/chagoz/competitive-intelligence"
FOOTER_RE = re.compile(r"<footer\b([^>]*)>(.*?)</footer\s*>", re.S | re.I)
HREF_RE = re.compile(r"<a\b[^>]*\bhref\s*=\s*['\"]([^'\"]*)['\"]", re.I)
LICENSE_HREF = re.compile(r"(^|/)LICENSE(\.md|\.txt)?([#?].*)?$", re.I)
LICENSE_LIT = re.compile(r"""(^|/|['"`])LICENSE(\.md|\.txt)?([#?][^'"`]*)?['"`]""", re.I | re.M)
REPO_LIT = re.compile(re.escape(REPO) + r"""(?=['"`/#?])""")
VERSION = re.compile(r"(?<![\w.])v?(\d+\.\d+\.\d+)(?![\w.]*\d)")
SCRIPT_RE = re.compile(r"<script\b([^>]*)>(.*?)</script\s*>", re.S | re.I)
SRC_RE = re.compile(r"\bsrc\s*=\s*['\"]([^'\"]+)['\"]", re.I)
DATA_VERSION = re.compile(r"\bdata-version\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))", re.I)
TAG_RE = re.compile(r"<[^>]*>")


def released(root):
    out = {h.plugin_version(root).lstrip("v")}
    path = os.path.join(root, "CHANGELOG.md")
    if os.path.isfile(path):
        out.update(re.findall(r"^`v?(\d+\.\d+\.\d+)`", h.read(path), re.M))
    return out


def text_of(html):
    t = re.sub(r"<(script|style)\b.*?</\1\s*>", " ", html, flags=re.S | re.I)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", TAG_RE.sub(" ", t)).strip()


def page_script(page, html):
    parts = []
    for attrs, body in SCRIPT_RE.findall(html):
        parts.append(body)
        m = SRC_RE.search(attrs)
        if m and not re.match(r"[a-z]+:|//", m.group(1), re.I):
            p = os.path.realpath(os.path.join(os.path.dirname(page), m.group(1).split("#")[0].split("?")[0]))
            if os.path.isfile(p):
                parts.append(h.read(p))
    return "\n".join(parts)


def script_facts(code):
    """What a script does for the footer: names it and sets an href, reads
    data-version, holds the LICENSE link, holds the repo link."""
    return {
        "foot": bool(re.search(r"data-foot|footer", code)) and "href" in code,
        "version": bool(re.search(r"data-version\b", code)
                        or re.search(r"dataset\s*(\.\s*version\b|\[\s*['\"]version['\"]\s*\])", code)),
        "license": bool(LICENSE_LIT.search(code)),
        "github": bool(REPO_LIT.search(code)),
    }


def run(root):
    versions = released(root)
    current = h.plugin_version(root)
    kit_path = os.path.join(root, "templates", "page-kit", "kit.js")
    kit = script_facts(h.read(kit_path)) if os.path.isfile(kit_path) else None
    errors = []
    for p in h.pages(root, errors=errors):
        name = h.rel(root, p)
        html = h.read(p)
        footers = FOOTER_RE.findall(html)
        if not footers:
            errors.append(f"{name}: no <footer> element")
            continue
        typed_v = typed_l = typed_g = False
        marked = False
        for attrs, inner in footers:
            text = text_of(inner)
            hrefs = HREF_RE.findall(inner)
            if any(v in versions for v in VERSION.findall(text)):
                typed_v = True
            if any(LICENSE_HREF.search(x) for x in hrefs):
                typed_l = True
            if any(re.match(re.escape(REPO) + r"(/|#|\?|$)", x) for x in hrefs):
                typed_g = True
            if re.search(r"(^|\s)data-foot\b", attrs, re.I) or not text:
                marked = True

        page_js = script_facts(page_script(p, html))
        open_ok = marked and page_js["foot"] and bool(kit and kit["foot"])

        def filled(item):
            return open_ok and page_js[item] and kit[item]

        dv = [next(x for x in m if x) if any(m) else "" for m in DATA_VERSION.findall(html)]
        dv_ok = bool(dv) and all(
            (lambda f: len(f) == 1 and f[0] in versions)(VERSION.findall(x.strip())) for x in dv)

        why_open = ""
        if not typed_v or not typed_l or not typed_g:
            if not marked:
                why_open = " (and no footer is marked to be filled at open: no data-foot, stored text not empty)"
            elif not page_js["foot"]:
                why_open = " (a footer is marked to be filled at open, but the page's script does not name the footer and set an href)"
            elif kit is None:
                why_open = " (a footer is marked to be filled at open, but templates/page-kit/kit.js is missing)"
            elif not kit["foot"]:
                why_open = " (a footer is marked to be filled at open, but templates/page-kit/kit.js does not name the footer and set an href)"

        if not typed_v and not (filled("version") and dv_ok):
            msg = (f"{name}: footer does not show a released plugin version (current {current} in "
                   f".claude-plugin/plugin.json, or a release in CHANGELOG.md)")
            if open_ok and not (page_js["version"] and kit["version"]):
                msg += "; the page's script and kit.js must both read data-version"
            elif open_ok and not dv:
                msg += "; the page carries no data-version attribute"
            elif open_ok:
                msg += "; a data-version attribute does not hold a released version: " + ", ".join(sorted(set(dv)))
            errors.append(msg + why_open)
        if not typed_l and not filled("license"):
            errors.append(f"{name}: footer has no link to the LICENSE" + why_open)
        if not typed_g and not filled("github"):
            errors.append(f"{name}: footer has no link to {REPO}" + why_open)
    return errors


if __name__ == "__main__":
    h.main(run)
