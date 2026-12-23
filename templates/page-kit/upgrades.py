"""Upgrade steps for pages built with an older page kit.

scripts/refresh-page.py gives an old digest or Stories page the current design
(operating-rules.md section 11). It keeps each view's content as it is on the
page and swaps the current kit in around it: styles, script, icons, header
and, on the digest page, the home. That is enough when a kit version changed
only styles or script. When a kit version changes how a block is built
(templates/page-kit/snippets.html), old views still hold the old markup, so
that version ships a step here that rewrites one view's HTML to the new
markup, without changing a word of it.

UPGRADES maps every kit version from 3 to templates/page-kit/VERSION to
(description, step). step is a function taking one view's outer HTML (the
whole <div class="view" ...> element) and returning it upgraded, or None
when that version did not change any block's markup. refresh-page.py applies,
in version order, every step above the old page's kit number (a page with no
kit number counts as kit 1). A step that changes a view's words, ids, links,
labels or the view's own attributes makes the refresh stop and the old page
stay.

A step must leave markup that is already upgraded as it is: a page with no
kit number counts as kit 1 and gets every step. A version that renames a
class old views use, or changes an icon they reference (kit.css,
icons.html), needs a step too, even though the check only enforces one when
snippets.html changes.

The kit-upgrade check (scripts/run-checks.py) fails when a version from 3 to
VERSION has no entry, and when snippets.html changed while the new version's
step is None.
"""

UPGRADES = {
    3: ("Kit 3 changed styles and script only: spacing after a lone Where we win box, room above a "
        "section reached by a jump, and links to a view the page lacks shown as plain text. "
        "No block's markup changed.", None),
    4: ("Kit 4 changed styles only: a table in a folded part stays inside the reading column, and a pick "
        "in the side menu lands below the header. No block's markup changed.", None),
    5: ("Kit 5 changed the profiles page builder only: it reads profile field names in either form, a threat "
        "or Talk/Implement written with a label or emoji, a note above the first section, and sections in their "
        "stored order. No block's markup changed.", None),
}
