"""C1: no page made with the kit shows a Share or Download PDF button, and
Copy link stays and works.

Read: templates/page-kit/snippets.html (the F1 header and every snippet),
icons.html, kit.css, kit.js, and every docs/examples/*-page.html (the kit's
styles and script live inside each page).
- Removed, in every snippet, in icons.html and on every example page: no
  element carries data-act print, mail, slack or copytext; no element is
  .tip.mn (the O4 share menu); no <use> points to #i-share or #i-dl; no
  element is named (aria-label, title) Share, Download, Download PDF,
  Print, Export, Send by email, Post to Slack or Copy the page text; no
  text shows "Download PDF", "Send by email", "Post to Slack" or "Copy the
  page text".
- No style rule names .mn (kit.css and each page's styles).
- No handler of the old actions (kit.js and each page's script): no
  window.print, no mailto:, no copytext, no 'print', 'mail' or 'slack'
  action name, no .mn. Comments are not read.
- Copy link stays: the F1 snippet's header holds one control named "Copy
  link" with #i-link; every example page's header (.hdr) holds exactly one
  element with data-act="link", named "Copy link", with #i-link. kit.js and
  each page's script handle data-act "link" by writing to the clipboard,
  and hide [data-act="link"] while data-address holds a "[... page
  address]" placeholder.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def copy_link_in_header(doc, where, need_act):
    hdrs = [n for n in doc.iter() if n.has("hdr")]
    if len(hdrs) != 1:
        return [f"{where}: expected one header (.hdr), found {len(hdrs)}"]
    hdr = hdrs[0]
    if need_act:
        found = [n for n in hdr.iter() if (n.attrs.get("data-act") or "").strip() == "link"]
    else:
        found = [n for n in hdr.iter() if (n.attrs.get("aria-label") or "").strip().lower() == "copy link"]
    if len(found) != 1:
        what = 'data-act="link"' if need_act else 'aria-label="Copy link"'
        return [f"{where}: the header holds {len(found)} Copy link controls ({what}); exactly one must stay"]
    n = found[0]
    errs = []
    if (n.attrs.get("aria-label") or "").strip().lower() != "copy link":
        errs.append(f"{where}: the header's Copy link control is not named aria-label=\"Copy link\"")
    if not n.uses("i-link"):
        errs.append(f"{where}: the header's Copy link control does not show #i-link")
    return errs


def run(root):
    errors = []
    snippets = h.read(root, h.SNIPPETS)
    errors += h.markup_faults(snippets, h.SNIPPETS)
    m = re.search(r'<section data-component="F1">(.*?)</section>', snippets, re.S)
    if not m:
        errors.append(f"{h.SNIPPETS}: no F1 header snippet (<section data-component=\"F1\">)")
    else:
        errors += copy_link_in_header(h.parse(m.group(1)), f"{h.SNIPPETS} F1", need_act=False)
    errors += h.markup_faults(h.read(root, h.ICONS), h.ICONS)
    errors += h.css_faults(h.read(root, h.KIT_CSS), h.KIT_CSS)
    js = h.read(root, h.KIT_JS)
    errors += h.js_faults(js, h.KIT_JS)
    errors += h.copy_link_js_faults(js, h.KIT_JS)
    for rel, raw in h.pages(root):
        errors += h.markup_faults(raw, rel)
        errors += h.css_faults(h.style_text(raw), rel + " (styles)")
        script = h.script_text(raw)
        errors += h.js_faults(script, rel + " (script)")
        errors += h.copy_link_js_faults(script, rel + " (script)")
        errors += copy_link_in_header(h.parse(raw), rel, need_act=True)
    return errors


if __name__ == "__main__":
    h.main(run)
