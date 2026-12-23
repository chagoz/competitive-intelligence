"""C5: about 26 profiles fit inside a scheduled run.

26 profiles are generated in a temp folder from the nine Groundline example
profiles (fixtures/current/), taken in turn and renamed: profile k (1 to 26)
is the ((k-1) mod 9)th example, its Name field followed by " " and k as two
digits ("Claimwise 01"), its file named after the new name ("claimwise-01.md").
Nothing else in the file changes.

Asserts:
 1. `scripts/render-profiles.py <folder> <out.html> --address <address>`
    exits 0 in under 60 seconds (wall time).
 2. The page carries <meta name="ci-page-kit" content="N"> in its head, N
    being templates/page-kit/VERSION, and the --address value in a
    data-address attribute, with no `[page address]` placeholder left in
    any data-address.
 3. Parity: for each of the 26, `digest_check.py parity <profile>
    --rendered <out.html> --view <file name without .md>` passes.
 4. No Signal history and no Working record: the page's visible text
    (scripts, styles, comments and tags removed) holds neither "Signal
    history" nor "Working record", and holds no "What happened" cell of a
    Signal history row that is not the profile's newest row and whose words
    appear nowhere else in the profile, leaving out rows with a Story cell
    (a story's steps are drawn in its Stories section).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

COUNT = 26
LIMIT = 60.0


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def generate(dst):
    os.makedirs(dst, exist_ok=True)
    bases = sorted(n for n in os.listdir(h.CURRENT) if n.endswith(".md"))
    made = []
    for k in range(1, COUNT + 1):
        text = h.read_file(os.path.join(h.CURRENT, bases[(k - 1) % len(bases)]))
        m = re.search(r'(?m)^("?Name"?:\s*"?)([^"\n]+)("?)\s*$', text)
        if not m:
            raise h.Fail(f"fixture {bases[(k - 1) % len(bases)]} has no Name field")
        name = f"{m.group(2).strip()} {k:02d}"
        text = text[:m.start()] + m.group(1) + name + m.group(3) + text[m.end():]
        fn = slug(name) + ".md"
        h.write(os.path.join(dst, fn), text)
        made.append(fn)
    return made


def history_only(text):
    """What happened cells of Signal history rows that are not the newest row, are no story step (empty Story
    cell: a story's steps are drawn in its Stories section) and whose words are nowhere else in the profile."""
    m = re.search(r"(?ms)^#{2,3} [^\n]*Signal history[^\n]*\n(.*?)(?=^#{1,2} |\Z)", text)
    if not m:
        return []
    rest = h.norm(text[:m.start()] + text[m.end():])
    lines = [l for l in m.group(1).splitlines() if l.strip().startswith("|")]
    if not lines:
        return []
    head = [c.strip().lower() for c in lines[0].strip().strip("|").split("|")]
    story = head.index("story") if "story" in head else None
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines
            if re.match(r"\|\s*\d{4}-\d{2}(-\d{2})?\s*\|", l)]
    if len(rows) < 2:
        return []
    newest = max(rows, key=lambda c: c[0])
    return [r[2] for r in rows if r is not newest and len(r) > 2 and len(r[2]) > 15
            and not (story is not None and len(r) > story and r[story])
            and h.norm(r[2]) not in rest]


def run(root):
    errors = []
    n = h.kit_version(root)
    with h.Scratch() as s:
        d = os.path.join(s.dir, "profiles")
        made = generate(d)
        out = os.path.join(s.dir, "profiles-page.html")
        code, txt, secs = h.render(root, d, out, timeout=600)
        if code != 0 or not os.path.isfile(out):
            return [f"render-profiles.py on {COUNT} profiles exits {code}: {h.short(txt)}"]
        if secs >= LIMIT:
            errors.append(f"render-profiles.py took {secs:.1f}s for {COUNT} profiles, not under {LIMIT:.0f}s")
        page = h.read_file(out)
        mv = h.meta_version(page)
        if mv != str(n):
            errors.append(f"the page carries ci-page-kit meta {mv!r} in its head, not {str(n)!r}")
        addrs = re.findall(r'\bdata-address="([^"]*)"', page)
        if h.ADDRESS not in addrs:
            errors.append(f"no data-address holds the --address value; data-address values: {addrs[:3]}")
        if any("[page address]" in a.lower() for a in addrs):
            errors.append("a data-address still holds the [page address] placeholder")
        text = h.visible(page)
        for word in ("Signal history", "Working record"):
            if word.lower() in text.lower():
                errors.append(f"the page shows '{word}'")
        for fn in made:
            for cell in history_only(h.read_file(os.path.join(d, fn))):
                if h.norm(cell) in text:
                    errors.append(f"{fn}: the Signal history row '{cell}' is drawn on the page")
        for fn in made:
            ok, o = h.parity(root, os.path.join(d, fn), out, fn[:-3])
            if not ok:
                errors.append(f"parity fails for {fn}: {h.short(o, 400)}")
    return errors


if __name__ == "__main__":
    h.main(run)
