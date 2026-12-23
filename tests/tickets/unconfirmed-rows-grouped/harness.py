"""Shared helpers for the unconfirmed-rows-grouped ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; a test that plants a
change writes its copy in a temp folder outside <pr_root> and removes it.

How the tests find things (stated in criteria.md, Reading chosen):
- A stored Other competitors row is one grey italic line
  "*<names> · <Quiet|Unconfirmed> · <note>*" (a closing backslash allowed).
  A grouped Unconfirmed row names two or more competitors, separated by
  ", ": "*Fernwood Advisory, Verdant · Unconfirmed · Their sites could not
  be read, so quiet is not confirmed.*". Two rows share a reason when their
  notes read the same words (case and punctuation aside).
- The weekly example: docs/examples/groundline-weekly-digest.md (stored)
  and docs/examples/groundline-digest-page.html (drawn), its weekly view
  (an element with data-view whose data-kind is weekly or whose key starts
  with week).
- The stored rows are the non-blank lines after "**Other competitors**" in
  the Competitor pulse section, up to a divider or the next heading.
- The drawn rows are the <tr> of the first table with classes tb and cmp
  after the "Other competitors" eyebrow in the weekly view. Its first cell
  holds the names, each a link with class cn; its second the status word;
  its third the note.
"""
import html as htmlmod
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK = "skills/weekly-digest/digest_check.py"
WEEKLY_MD = "docs/examples/groundline-weekly-digest.md"
WEEKLY_PAGE = "docs/examples/groundline-digest-page.html"
DESIGN = "docs/design-system.md"
STRUCTURE = "templates/digest-template-structure.md"
ADAPTERS = "templates/read-layer-adapters.md"

ROW = re.compile(r"^\*([^*·]+?) · (Quiet|Unconfirmed) · ([^*]{3,})\*\\?$")
# A grouped Unconfirmed row written as an example inside a rule text (names may be placeholders).
GROUPED_EXAMPLE = re.compile(r"\*?[^*·\n|`]+?, [^*·\n|`]+? · Unconfirmed · [^*\n|`]{3,}")


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    try:
        errors = fn(root) or []
    except Fail as e:
        errors = [str(e)]
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        sys.exit(1)
    print("PASS")
    sys.exit(0)


def path(root, rel):
    return os.path.join(root, rel)


def read(root, rel):
    try:
        with open(path(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def norm(s):
    return " ".join(s.split())


def words(s):
    """Lowercase words for loose comparison: marks, quotes and punctuation dropped."""
    s = htmlmod.unescape(s)
    s = s.replace("’", "'").replace("‘", "'")
    s = re.sub(r"[*_`>\\\"]", " ", s)
    s = re.sub(r"[^\w'&]+", " ", s.lower())
    return norm(s)


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", htmlmod.unescape(name).lower()).strip("-")


def short(out, n=600):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


# ------------------------------------------------------------ stored rows

def row(line):
    """dict(names, status, note) for a stored row, or None."""
    m = ROW.match(line.strip())
    if not m:
        return None
    names = [n.strip() for n in m.group(1).split(", ")]
    return dict(names=names, status=m.group(2), note=m.group(3).strip(), text=line.strip())


def other_span(lines):
    """(index of the **Other competitors** label, index after its last row) in Competitor pulse."""
    start = next((i for i, l in enumerate(lines) if l.startswith("## ") and "competitor pulse" in l.lower()), None)
    if start is None:
        raise Fail(f"{WEEKLY_MD} has no Competitor pulse section")
    lab = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ") or lines[i].strip() == "**Other competitors**"), None)
    if lab is None or lines[lab].startswith("## "):
        raise Fail(f"{WEEKLY_MD}: Competitor pulse has no '**Other competitors**' label")
    end = lab + 1
    while end < len(lines) and not (lines[end].startswith("#") or lines[end].strip() == "---"):
        end += 1
    return lab, end


def stored_rows(md):
    lines = md.splitlines()
    lab, end = other_span(lines)
    return [l.strip() for l in lines[lab + 1:end] if l.strip()]


def replace_rows(md, new_rows):
    """The digest with its Other competitors rows replaced by new_rows (backslashes added)."""
    lines = md.splitlines()
    lab, end = other_span(lines)
    body = [r + ("\\" if i < len(new_rows) - 1 else "") for i, r in enumerate(new_rows)]
    return "\n".join(lines[:lab + 1] + [""] + body + [""] + lines[end:]) + "\n"


# ------------------------------------------------------------ drawn rows

def weekly_view(raw):
    """(view key, offset of its start tag)."""
    for m in re.finditer(r"<[a-zA-Z][^>]*\bdata-view=\"([^\"]+)\"[^>]*>", raw):
        tag = m.group(0)
        kind = re.search(r'data-kind="([^"]*)"', tag)
        if (kind and kind.group(1).lower().startswith("week")) or m.group(1).lower().startswith("week"):
            return m.group(1), m.start()
    raise Fail(f"{WEEKLY_PAGE} has no weekly view (data-kind weekly or a key starting with week)")


def cmp_table(raw):
    """(start, end) of the Other competitors table in the weekly view."""
    _, at = weekly_view(raw)
    m = re.compile(r"(?is)<p\b[^>]*class=\"[^\"]*\beyebrow\b[^\"]*\"[^>]*>\s*Other competitors\s*</p>").search(raw, at)
    if not m:
        raise Fail(f"{WEEKLY_PAGE}: the weekly view has no 'Other competitors' eyebrow")
    t = re.compile(r"(?is)<table\b[^>]*class=\"[^\"]*\btb\b[^\"]*\bcmp\b[^\"]*\"[^>]*>.*?</table>").search(raw, m.end())
    if not t:
        raise Fail(f"{WEEKLY_PAGE}: no table.tb.cmp after the Other competitors eyebrow")
    return t.start(), t.end()


def text(h):
    return norm(htmlmod.unescape(re.sub(r"(?is)<svg\b.*?</svg>|<[^>]+>", " ", h)))


def links(cell):
    out = []
    for m in re.finditer(r"(?is)<a\b([^>]*)>(.*?)</a>", cell):
        attrs = m.group(1)
        cls = re.search(r'class="([^"]*)"', attrs)
        href = re.search(r'href="([^"]*)"', attrs)
        out.append(dict(cn=bool(cls and "cn" in cls.group(1).split()), href=htmlmod.unescape(href.group(1)) if href else "",
                        name=text(m.group(2)), span=m.span()))
    return out


def drawn_rows(raw):
    """[dict(start, end, cells (raw html), names (links), status, note, alert)] of the drawn table."""
    s, e = cmp_table(raw)
    out = []
    for m in re.finditer(r"(?is)<tr\b[^>]*>(.*?)</tr>", raw[s:e]):
        cells = re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", m.group(1))
        if len(cells) < 3:
            continue
        out.append(dict(start=s + m.start(), end=s + m.end(), html=m.group(0), cells=cells,
                        names=links(cells[0]), first=text(cells[0]), status=text(cells[1]),
                        alert="#i-alert" in cells[1], note=text(cells[2])))
    return out


def grouped_pair(root):
    """The first stored grouped Unconfirmed row and the drawn row naming the same first name."""
    md = read(root, WEEKLY_MD)
    raw = read(root, WEEKLY_PAGE)
    stored = [row(l) for l in stored_rows(md)]
    g = next((r for r in stored if r and r["status"] == "Unconfirmed" and len(r["names"]) >= 2), None)
    if g is None:
        raise Fail(f"{WEEKLY_MD}: Other competitors holds no grouped Unconfirmed row "
                   "('*<A>, <B> · Unconfirmed · <note>*'); rows: " + "; ".join(stored_rows(md)))
    drawn = drawn_rows(raw)
    d = next((r for r in drawn if r["names"] and words(r["names"][0]["name"]) == words(g["names"][0])), None)
    if d is None:
        raise Fail(f"{WEEKLY_PAGE}: no drawn Other competitors row opens with {g['names'][0]}; "
                   "drawn rows: " + "; ".join(r["first"] for r in drawn))
    return md, raw, stored, g, drawn, d


# ------------------------------------------------------------ the scripts

def run_script(root, args, timeout=120):
    try:
        p = subprocess.run([sys.executable, "-I", "-B"] + args, cwd=root, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, (p.stdout + p.stderr)


def check_ok(code, out):
    return code == 0 and re.search(r"(?m)^PASS\b", out or "") is not None


def payload(root, md_path):
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    code, out = run_script(root, [check, "payload", md_path])
    return check_ok(code, out), out


def parity(root, source, rendered, view):
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    code, out = run_script(root, [check, "parity", source, "--rendered", rendered, "--view", view])
    return check_ok(code, out), out


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="urg-")
        return self

    def write(self, name, body):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(body)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)
