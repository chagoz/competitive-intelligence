"""C2: profiles and story pages (and every other example page) use the same
shared style, nothing copied per page.

- The shared style is found from templates/read-layer-adapters.md (see
  harness.py): at least one .css file named on a Claude line.
- Every page under docs/ (a digest or edition, a profiles and a stories page
  are required) takes its styling from that shared style: at least one shared
  .css file is used by every page, either embedded unchanged in the page's
  <style> (compared after dropping comments and whitespace) or linked with
  <link rel="stylesheet"> to the repo file itself.
- After the embedded shared files are taken out, what is left of the page's
  own CSS (its <style> blocks plus any linked non-shared .css) is at most
  800 characters once normalised: no page carries its own large style block.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

OWN_LIMIT = 800


def run(root):
    files, folders = h.shared_style(root)
    shared = {f: h.norm_css(h.read(f)) for f in files}
    shared = {f: t for f, t in shared.items() if t}
    if not shared:
        raise h.Fail("the shared style files are empty: " + ", ".join(h.rel(root, f) for f in files))
    pages = h.pages(root, folders)
    errors = []
    used_by_all = set(shared)
    for p in pages:
        name = h.rel(root, p)
        html = h.read(p)
        inline, linked = h.page_styles(root, p, html)
        own = h.norm_css("\n".join(inline))
        used = set()
        for f, t in sorted(shared.items(), key=lambda kv: -len(kv[1])):
            if t in own:
                own = own.replace(t, "")
                used.add(f)
        for l in linked:
            if l in shared:
                used.add(l)
            else:
                own += h.norm_css(h.read(l))
        if not used:
            errors.append(f"{name}: its styling does not come from the shared style "
                          "(no shared .css file is embedded unchanged or linked)")
        if len(own) > OWN_LIMIT:
            errors.append(f"{name}: carries {len(own)} characters of its own CSS beyond the shared style "
                          f"(limit {OWN_LIMIT}): styles are copied per page")
        used_by_all &= used
    if not errors and not used_by_all:
        errors.append("no shared .css file is used by every page: the pages do not share one style")
    return errors


if __name__ == "__main__":
    h.main(run)
