"""C2 (f), round 1 B6: the docs give Claude Code users an install command.

The setup guide gives Claude Code users update commands only. The plugin
installs in Claude Code with `/plugin marketplace add <repository>` then
`/plugin install <plugin>@<marketplace>`; the plugin and marketplace names
are read from .claude-plugin/marketplace.json (the marketplace "name" and
its first plugin's "name"), not hard-coded.

Asserts: README.md or docs/setup-guide.md holds
 1. `/plugin marketplace add ` followed by a repository (a token with a
    slash, such as owner/repo or a URL);
 2. `/plugin install <plugin>@<marketplace>` with the names above.
Exit 0 pass, 1 fail.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

raw = h.read(".claude-plugin/marketplace.json")
problems = []
try:
    mk = json.loads(raw or "")
    market = mk["name"]
    plugin = mk["plugins"][0]["name"]
except Exception as e:  # noqa: BLE001
    h.finish([f".claude-plugin/marketplace.json could not be read for names: {e}"], "")
text = "\n".join(t for t in (h.read("README.md"), h.read("docs/setup-guide.md")) if t)
if not re.search(r"/plugin marketplace add\s+\S*/\S*", text):
    problems.append("neither README.md nor docs/setup-guide.md gives `/plugin marketplace add <repository>`")
install = f"/plugin install {plugin}@{market}"
if install not in text:
    problems.append(f"neither README.md nor docs/setup-guide.md gives `{install}`")
h.finish(problems, "the docs give the Claude Code install commands")
