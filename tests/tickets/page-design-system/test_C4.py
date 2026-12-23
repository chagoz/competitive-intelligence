"""C4: phone, dark mode and no italic hold on every page.

Shared style (all shared .css files together, comments ignored):
- has an @media block with prefers-color-scheme: dark;
- has a phone breakpoint: an @media or @container query with max-width (or
  width <=) at or below 760px;
- sets em, i and cite to font-style: normal (each selector in a rule that
  declares font-style: normal);
- contains no "italic" at all (no font-style: italic, no font: italic ...).
Every page under docs/ (see harness.py):
- its effective CSS (<style> blocks plus linked local .css) also has the dark
  block and the phone breakpoint, and no "italic";
- contains no <em> tag, no <i> holding text (an <i> with only attributes and
  no text, like <i class="dot"></i>, is fine) and no inline style with italic.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

DARK_RE = re.compile(r"@media[^{]*prefers-color-scheme\s*:\s*dark", re.I)
PHONE_RE = re.compile(r"@(?:media|container)[^{]*?(?:max-width\s*:\s*|width\s*<=?\s*)(\d+(?:\.\d+)?)px", re.I)
RULE_RE = re.compile(r"([^{}]+)\{([^{}]*)\}")


def shown(w):
    """Print a width the way earlier runs did: 760.0, 12.5."""
    return f"{w:.1f}" if w == w.to_integral_value() else str(w.normalize())


def css_faults(css, where):
    css = h.strip_comments(css)
    errors = []
    if not DARK_RE.search(css):
        errors.append(f"{where}: no @media (prefers-color-scheme: dark) block")
    widths = [Decimal(w) for w in PHONE_RE.findall(css)]
    if not any(w <= 760 for w in widths):
        errors.append(f"{where}: no phone breakpoint (max-width at or below 760px)"
                      + (f"; found [{', '.join(shown(w) for w in sorted(set(widths)))}]" if widths else ""))
    if re.search(r"italic", css, re.I):
        errors.append(f"{where}: CSS contains italic")
    return errors


def run(root):
    errors = []
    try:
        shared = h.shared_css_text(root)
    except h.Fail as e:
        errors.append(str(e))
        shared = {}
    all_css = "\n".join(shared.values())
    if shared:
        errors += css_faults(all_css, "shared style")
    normal = set()
    for sel, body in RULE_RE.findall(h.strip_comments(all_css)):
        if re.search(r"font-style\s*:\s*normal", body, re.I):
            for s in sel.split(","):
                last = re.split(r"[\s>+~]+", s.strip())[-1]
                normal.add(re.sub(r"[:\[.#].*$", "", last).lower())
    for tag in ("em", "i", "cite"):
        if shared and tag not in normal:
            errors.append(f"shared style: {tag} is not set to font-style: normal")
    folders = []
    if shared:
        _, folders = h.shared_style(root)
    for p in h.pages(root, folders, errors):
        name = h.rel(root, p)
        html = h.read(p)
        errors += css_faults(h.effective_css(root, p, html), name)
        if re.search(r"<em\b", html, re.I):
            errors.append(f"{name}: contains <em>")
        for body in re.findall(r"<i\b[^>]*>(.*?)</i\s*>", html, re.S | re.I):
            if re.sub(r"<[^>]*>", "", body).strip():
                errors.append(f"{name}: contains <i> used for text: <i>{body.strip()[:40]}</i>")
                break
        if re.search(r"\bstyle\s*=\s*(\"[^\"]*italic[^\"]*\"|'[^']*italic[^']*')", html, re.I):
            errors.append(f"{name}: inline style with italic")
    return errors


if __name__ == "__main__":
    h.main(run)
