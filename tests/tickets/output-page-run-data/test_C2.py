"""C2: each edition view on the example page carries its run data as
attributes.

Read: docs/examples/groundline-digest-page.html and
.claude-plugin/plugin.json. The edition views are found as harness.py says
(views other than the home, outermost only); there must be at least one.
Each edition view element itself carries:
- data-published: an ISO date, YYYY-MM-DD (a time after it, as
  2026-11-30T08:00Z, is allowed);
- data-by: "a run with the operator" or "a scheduled run", in any case,
  spaces collapsed;
- data-version: "v" plus the version in .claude-plugin/plugin.json, exactly;
- data-kind: weekly, flash or monthly, in any case.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ISO = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])(T[\d:.]+(Z|[+-]\d{2}:?\d{2})?)?$")
BY = {"a run with the operator", "a scheduled run"}
KINDS = {"weekly", "flash", "monthly"}


def run(root):
    version = "v" + h.plugin_version(root)
    _, doc = h.page(root)
    eds = h.edition_views(doc)
    if not eds:
        return [f"{h.PAGE} has no edition view (an element with data-view, data-kind or class view, other than the home)"]
    errors = []
    for e in eds:
        name = e.attrs.get("data-view") or e.attrs.get("id") or f"<{e.tag} class=\"{e.attrs.get('class', '')}\">"
        a = e.attrs
        if "data-published" not in a:
            errors.append(f"edition view {name}: no data-published")
        elif not ISO.match(a["data-published"].strip()):
            errors.append(f"edition view {name}: data-published is not an ISO date: {a['data-published']!r}")
        if "data-by" not in a:
            errors.append(f"edition view {name}: no data-by")
        elif h.norm(a["data-by"]).lower() not in BY:
            errors.append(f"edition view {name}: data-by is {a['data-by']!r}, not 'a run with the operator' or 'a scheduled run'")
        if "data-version" not in a:
            errors.append(f"edition view {name}: no data-version")
        elif a["data-version"].strip() != version:
            errors.append(f"edition view {name}: data-version is {a['data-version']!r}, not {version!r} from {h.PLUGIN}")
        if "data-kind" not in a:
            errors.append(f"edition view {name}: no data-kind")
        elif a["data-kind"].strip().lower() not in KINDS:
            errors.append(f"edition view {name}: data-kind is {a['data-kind']!r}, not weekly, flash or monthly")
    return errors


if __name__ == "__main__":
    h.main(run)
