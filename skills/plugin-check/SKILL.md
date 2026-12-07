---
name: plugin-check
description: Install check for this plugin. Use only when the user asks to run the plugin check.
---

# Plugin check

Confirms that the method files outside the skills folder ship with the plugin and can be read at runtime.

1. Find the plugin's root folder: two levels above this skill's folder.
2. List the folders at that root.
3. Open `rules/operating-rules.md` at that root and quote its first line exactly.
4. Open `templates/digest-template-structure.md` at that root and quote its first line exactly.
5. Report the exact paths you opened and the tool you used. If a file cannot be opened, say "could not open" and what you tried. Never guess a line.
6. End the report with this line, exactly: `Method build: update test 1, 2026-11-30.`
