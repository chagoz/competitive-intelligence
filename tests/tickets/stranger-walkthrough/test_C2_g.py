"""C2 (g), round 1 B7: the README's Get started tells the reader to fork
first.

The setup guide's GitHub path starts with forking the repository (the
plugin dialog lists your own repositories). The README's Get started
section skips it, so a stranger following the README alone cannot find
the repository in the dialog.

Asserts, in the "Get started" section of README.md (HTML comments
removed, up to the next heading of the same level):
 1. a sentence or list item tells the reader to fork ("fork", any form;
    GitHub need not be named). A mention that says not to fork ("do not
    fork", "no need to fork", "you don't need to fork", "forking is not needed") does not count;
 2. that fork step comes before the first mention of the Claude plugin
    dialog ("Customize" or "Plugins"), when the section has one.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

readme = h.read("README.md")
if readme is None:
    h.finish(["README.md is missing"], "")
sec = h.section(readme, r"^get started\b")
if sec is None:
    h.finish(['README.md has no "Get started" section'], "")
DIALOG = re.compile(r"customize|plugins", re.I)
NOT_NEEDED = re.compile(r"fork\w*\s+(is|isn['’]t|are)\s+(not\b|optional|unnecessary|never)")
status = None
for s in h.sentences(sec):
    low = s.lower()
    fork = next((m for m in re.finditer(r"\bfork", low)
                 if not h.negated(low, m.start()) and not NOT_NEEDED.match(low, m.start())), None)
    dialog = DIALOG.search(low)
    if fork and (not dialog or fork.start() < dialog.start()):
        status = "ok"
        break
    if dialog:
        status = "dialog first"
        break
if status == "ok":
    h.finish([], "README.md Get started tells the reader to fork first")
if status == "dialog first":
    h.finish(["README.md Get started sends the reader to the plugin dialog before the fork step"], "")
h.finish(["README.md Get started never tells the reader to fork the repository"], "")
