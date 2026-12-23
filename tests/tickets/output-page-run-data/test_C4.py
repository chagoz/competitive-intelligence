"""C4: there is no hub stamp line anywhere.

Read: templates/read-layer-adapters.md, rules/operating-rules.md, every
file under templates/page-kit/, and docs/examples/groundline-digest-page.html.
None of them holds `id="stamp"` (single, double or no quotes, spaces around
= allowed, any case) or "Last edition added on" (any case, spaces
collapsed). Binary files in the page kit (fonts) are skipped.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

STAMP_ID = re.compile(r"""\bid\s*=\s*["']?stamp(?![\w-])""", re.I)
STAMP_TEXT = re.compile(r"last\s+edition\s+added\s+on", re.I)


def run(root):
    files = [h.ADAPTER, h.RULES, h.PAGE]
    kit = os.path.join(root, h.KIT_DIR)
    if not os.path.isdir(kit):
        raise h.Fail(f"{h.KIT_DIR} is missing")
    for d, _, fs in os.walk(kit):
        for f in sorted(fs):
            files.append(os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/"))
    errors = []
    for rel in files:
        try:
            with open(os.path.join(root, rel), encoding="utf-8") as fh:
                text = fh.read()
        except UnicodeDecodeError:
            continue
        except OSError as e:
            errors.append(f"cannot read {rel}: {e}")
            continue
        if STAMP_ID.search(text):
            errors.append(f'{rel} holds id="stamp"')
        if STAMP_TEXT.search(text):
            errors.append(f'{rel} holds "Last edition added on"')
    return errors


if __name__ == "__main__":
    h.main(run)
