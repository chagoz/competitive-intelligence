"""C2: the parity check passes on every profile view of the example profiles
page, against the stored profile it was built from.

Read: docs/examples/groundline-profiles-page.html. The profile views are the
elements carrying data-view, other than the home (the one carrying
data-default); there must be at least one. The stored profiles live in
docs/examples/groundline-profiles/, one file <view key>.md per profile view.
For each view key: the file exists, and
  python3 -I -B skills/weekly-digest/digest_check.py parity
    docs/examples/groundline-profiles/<key>.md
    --rendered docs/examples/groundline-profiles-page.html --view <key>
exits 0 and prints PASS. Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    raw = h.read(root, h.PROFILES_PAGE)
    keys = h.profile_keys(h.parse(raw))
    if not keys:
        return [f"{h.PROFILES_PAGE} has no profile view (data-view without data-default)"]
    if not os.path.isdir(h.path(root, h.PROFILES_DIR)):
        return [f"{h.PROFILES_DIR}/ is missing: the stored Groundline profiles the page was built from are not in the repo"]
    errors = []
    for k in keys:
        rel = f"{h.PROFILES_DIR}/{k}.md"
        if not os.path.isfile(h.path(root, rel)):
            errors.append(f"profile view {k}: {rel} is missing")
            continue
        ok, out = h.parity(root, h.path(root, rel), h.path(root, h.PROFILES_PAGE), k)
        if not ok:
            errors.append(f"profile view {k}: parity against {rel} does not pass:\n" + h.short(out, 400))
    return errors


if __name__ == "__main__":
    h.main(run)
