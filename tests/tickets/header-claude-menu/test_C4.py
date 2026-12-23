"""C4: CHANGELOG.md's 2.27.0 entry announces that Share and download are in
Claude's ••• menu, and the plugin is at or above 2.27.0.

Read: CHANGELOG.md, .claude-plugin/plugin.json.
- The 2.27.0 entry is the line that opens with `` `2.27.0` ``, up to the
  next line that opens with a version in code, `` `N.N.N` ``. There is
  exactly one such entry.
- plugin.json's "version" is at or above 2.27.0.
- The bold headline (the first **...** on the entry's first line) holds
  "•••" (or "⋯", "three dots") and names sharing ("share") and download
  ("download" or "export").
- The entry has a "**What it gives you:**" line and a "**What you do:**"
  line.
Exit 0 pass, 1 fail.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

V = "2.27.0"
TARGET = h.version_tuple(V)


def run(root):
    errors = []
    log = h.read(root, h.CHANGELOG)
    try:
        version = json.loads(h.read(root, h.PLUGIN)).get("version", "")
    except ValueError as e:
        raise h.Fail(f"{h.PLUGIN} is not JSON: {e}")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version or ""):
        errors.append(f"{h.PLUGIN}: version {version!r} is not N.N.N")
    elif h.version_tuple(version) < TARGET:
        errors.append(f"{h.PLUGIN}: version {version} is below {V}")
    ls = log.splitlines()
    starts = [i for i, l in enumerate(ls) if re.match(r"^`\d+\.\d+\.\d+`", l)]
    hits = [i for i in starts if ls[i].startswith(f"`{V}`")]
    if not hits:
        raise h.Fail(f"{h.CHANGELOG}: no entry line opening with `{V}`")
    if len(hits) > 1:
        errors.append(f"{h.CHANGELOG}: {len(hits)} entry lines open with `{V}`")
    first = hits[0]
    later = [i for i in starts if i > first]
    end = later[0] if later else len(ls)
    entry = ls[first:end]
    v = V
    m = re.search(r"\*\*(.+?)\*\*", entry[0])
    if not m:
        errors.append(f"{h.CHANGELOG}: the {v} entry has no bold headline")
    else:
        hl = m.group(1)
        if not h.DOTS.search(hl):
            errors.append(f"{h.CHANGELOG}: the {v} headline does not name Claude's ••• menu: {hl!r}")
        if not re.search(r"\bshar(e|ing)\b", hl, re.I):
            errors.append(f"{h.CHANGELOG}: the {v} headline does not name sharing: {hl!r}")
        if not re.search(r"\bdownload|\bexport", hl, re.I):
            errors.append(f"{h.CHANGELOG}: the {v} headline does not name download or export: {hl!r}")
    body = "\n".join(entry)
    for lab in ("What it gives you:", "What you do:"):
        if not re.search(r"\*\*" + re.escape(lab) + r"\*\*", body):
            errors.append(f"{h.CHANGELOG}: the {v} entry has no \"**{lab}**\" line")
    return errors


if __name__ == "__main__":
    h.main(run)
