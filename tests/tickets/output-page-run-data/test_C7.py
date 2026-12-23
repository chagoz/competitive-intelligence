"""C7: the adapter's Claude Artifact rows describe sharing as the page has
it.

Read: templates/read-layer-adapters.md. A Claude unit is a paragraph, or one
line of it (a table row, a list item), that mentions "Claude", or any line
of the Claude Artifact output page note or profile view note.
- Header icon: some Claude unit names the header with "copy link" (any
  case).
- Claude's menu: some Claude unit names Claude's own menu ("•••") with
  "Share" and "Export".
  (Changed 15 Dec 2026 by the header-claude-menu ticket: the header's
  download icon and share menu, send by email, post to Slack and copy the
  page text, are removed; Share and Export are Claude's ••• menu next to
  the page name. Before, these two bullets asked for "download" with
  "copy link" in the header, and for that share menu.)
- No Copy profile button in profile content: no sentence of the adapter
  that holds "Copy profile" places it as a button in the view ("opens
  with", "button", "under its/the", "top of", "in/inside the/each/a
  profile") unless the same sentence names the "menu" (it may live in the
  share menu, as docs/design-system.md, section 11 says).
- No Copy link under an edition's title: no sentence holds "Copy link"
  followed within a few words by "under its title", "under the title" or
  "under each title", and none says an edition holds a Copy link.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

UNDER_TITLE = re.compile(r"copy link[^.]{0,40}\bunder (its|the|each|an?)\b[^.]{0,20}\btitle", re.I)
IN_PROFILE = re.compile(r"\b(opens? with|buttons?|under (its|the)|top of|(in|inside) (the|each|a) profile)\b", re.I)
IN_EDITION = re.compile(r"\bedition\b[^.]{0,30}\b(holds|has|carries|opens with)\b[^.]{0,20}\bcopy link\b", re.I)


def claude_units(adapter, root):
    us = [u for u in h.units(adapter) if "Claude" in u]
    for name, must in (("output page", ["Claude Artifact", "output page"]), ("profile view", ["Claude Artifact", "profile view"])):
        try:
            us += h.units(h.block(adapter, must, name))
        except h.Fail:
            pass
    return us


def run(root):
    adapter = h.read(root, h.ADAPTER)
    errors = []
    us = claude_units(adapter, root)
    if not any(re.search(r"\bheader\b", u, re.I) and re.search(r"\bcopy link\b", u, re.I) for u in us):
        errors.append(f"{h.ADAPTER}: no Claude Artifact row puts copy link in the header")
    if not any("•••" in u and re.search(r"\bshare\b", u, re.I) and re.search(r"\bexport\b", u, re.I)
               for u in us):
        errors.append(f"{h.ADAPTER}: no Claude Artifact row says Share and Export are Claude's ••• menu")
    for s in h.sentences(adapter):
        if re.search(r"copy profile", s, re.I) and IN_PROFILE.search(s) and not re.search(r"\bmenu\b", s, re.I):
            errors.append(f"{h.ADAPTER} puts a Copy profile button outside the share menu: {s[:140]!r}")
        if UNDER_TITLE.search(s) or IN_EDITION.search(s):
            errors.append(f"{h.ADAPTER} puts a Copy link button inside an edition: {s[:140]!r}")
    return errors


if __name__ == "__main__":
    h.main(run)
