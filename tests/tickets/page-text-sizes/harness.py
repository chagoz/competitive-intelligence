"""Shared helpers for the page-text-sizes ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Files are read from <pr_root>; nothing is written there (test_C2
works on a temporary copy).

The reading these helpers implement is stated in criteria.md:
- A size is "named" when it is a px value in the Size column of the type
  roles table in section 2 of docs/design-system.md, or a px value in a
  text-size exception clause (see named_sizes below).
- "The shared page style" is every .css file in templates/page-kit/ except
  sheet.css (the internal component sheet's own style).
"""
import os
import re
import sys
from fractions import Fraction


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


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {path}: {e}")


def rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, "/")


# ------------------------------------------------------------ named sizes

PX = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)px\b")
# In an exception clause only, "10/11px" names both 10px and 11px.
PX_PAIR = re.compile(r"(?<![\w./])(\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)px\b")
# Where and how a size is named; failure messages repeat it so a builder knows
# exactly what to write.
HOW_TO_NAME = (
    "A size is named in docs/design-system.md in one of two places only: (1) the Size column "
    "of a row of the section 2 roles table (a table under '## 2. ...' with Role and Size "
    "columns), at most 2 px sizes per row, with a role name and what it is used for; or "
    "(2) a text-size exception: the Rule cell of the row of the '## ... Validated details' "
    "table whose first cell contains 'Exception' (for example 'Exceptions'), or a non-table "
    "line of section 2 starting 'Exceptions:'. Exception text is split into clauses on ';'. "
    "A clause names its sizes only when it has at least 3 words, says what text it is for "
    "(text, size, letters, caps, type, font, title, label, words, nav, brand or heading), is "
    "not about spacing (padding, margin, width, height, between, indent) and names at most "
    "2 sizes, written as '10px' or as '10/11px' for two. Example: 'the brand keeps its "
    "ported size, 16px; strip letters are 10/11px to fit the cells'. Exceptions may add at "
    "most 3 sizes no role names.")
# A clause names a text size only when it says it is about text ...
TEXT_WORD = re.compile(r"\b(text|size|sizes|sized|letters?|caps|type|font|fonts|title|titles|"
                       r"label|labels|words?|nav|brand|heading|headings)\b", re.I)
# ... and is not about spacing.
SPACE_WORD = re.compile(r"\b(pad\w*|margin\w*|wide|width|height|tall|between|indent\w*)\b", re.I)
MAX_PX_PER_CLAUSE = 2
MIN_WORDS_PER_CLAUSE = 3
MAX_EXCEPTION_SIZES = 3
# A roles table row is one role with one size, or one size and its phone size.
MAX_PX_PER_ROLE = 2
# The scale today is 8 role sizes; the owner's decision keeps 3 named
# exceptions. These caps leave room for a role or two more, but stop a doc from
# naming its way out by listing every size the style happens to use.
MAX_ROLE_SIZES = 10
MAX_NAMED_SIZES = 12
# A role that covers whatever is left is not a role.
CATCH_ALL_ROLE = re.compile(r"^\W*(others?|misc\w*|rest|remaining|fallback|catch[- ]?all|"
                            r"anything( else)?|everything( else)?|extras?)\W*$", re.I)
CATCH_ALL_USE = re.compile(r"\b(anything|everything|whatever|misc\w*|catch[- ]?all|fallback|"
                           r"remaining|the rest|any other|all other|other (?:sizes?|text|uses?|cases?|places?))\b",
                           re.I)


def num(s):
    v = Fraction(s)
    return int(v) if v.denominator == 1 else v


def fmt(v):
    if isinstance(v, Fraction):
        return f"{v.numerator / v.denominator:g}px"
    return f"{v}px"


def sections(text):
    """{heading line: [lines]} for every '## ' section."""
    out, cur = {}, None
    for line in text.splitlines():
        if re.match(r"##\s+\S", line) and not line.startswith("###"):
            cur = line.strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def cells(line):
    s = line.strip()
    if not s.startswith("|"):
        return None
    s = s.strip("|")
    return [c.strip() for c in s.split("|")]


def tables(lines):
    """Every markdown table in lines as (header cells, [row cells])."""
    out, i = [], 0
    while i < len(lines):
        head = cells(lines[i])
        sep = cells(lines[i + 1]) if i + 1 < len(lines) else None
        if head and sep and all(re.fullmatch(r":?-{2,}:?", c) for c in sep if c):
            rows, j = [], i + 2
            while j < len(lines) and cells(lines[j]) is not None:
                rows.append(cells(lines[j]))
                j += 1
            out.append((head, rows))
            i = j
        else:
            i += 1
    return out


def clause_sizes(clause):
    """The px sizes a text-size exception clause names, or (None, reason)."""
    pxs = []
    for a, b in PX_PAIR.findall(clause):
        pxs += [num(a), num(b)]
    pxs += [num(x) for x in PX.findall(PX_PAIR.sub(" ", clause))]
    if not pxs:
        return [], None
    words = [w for w in re.findall(r"[A-Za-z]+", clause) if w.lower() != "px"]
    if not TEXT_WORD.search(clause):
        return None, "does not say it is about text (size, letters, caps, title, label, nav, brand ...)"
    if SPACE_WORD.search(clause):
        return None, "is about spacing (padding, margin, gap, width ...)"
    if len(pxs) > MAX_PX_PER_CLAUSE:
        return None, f"names {len(pxs)} sizes; one exception names at most {MAX_PX_PER_CLAUSE}"
    if len(words) < MIN_WORDS_PER_CLAUSE:
        return None, "does not say what the size is for"
    return pxs, None


def exception_clauses(sec2_lines, validated_lines):
    """Text of every exception clause: the Rule cell of a Validated details row
    whose first cell contains 'exception' (Exceptions, Type exceptions ...),
    and any non-table line of section 2 that starts with 'Exception:' or
    'Exceptions:' (any case, spacing, bold, or a word or two before it such as
    'Type exceptions:'); split on ';'."""
    texts = []
    for head, rows in tables(validated_lines):
        for r in rows:
            if r and re.search(r"exception", r[0], re.I):
                texts.append(" ".join(r[1:2]) if len(r) > 1 else "")
    for line in sec2_lines:
        if line.strip().startswith("|"):
            continue
        m = re.match(r"\s*(?:[-*+]\s+)?[*_]*\s*(?:[A-Za-z-]+\s+){0,2}?exceptions?\s*[*_]*\s*:\s*[*_]*\s*(.*)$",
                     line, re.I)
        if m:
            texts.append(m.group(1))
    out = []
    for t in texts:
        out += [c.strip() for c in t.split(";") if c.strip()]
    return out


def named_sizes(root):
    """Return (roles {size: [role]}, exceptions {size: [clause]}, notes).
    Raises Fail when the roles table cannot be found or a rule is broken."""
    path = os.path.join(root, "docs", "design-system.md")
    if not os.path.isfile(path):
        raise Fail("docs/design-system.md does not exist")
    secs = sections(read(path))
    sec2 = next((v for k, v in secs.items() if re.match(r"##\s+2\.", k)), None)
    if sec2 is None:
        raise Fail("docs/design-system.md has no section 2 ('## 2. ...')")
    validated = next((v for k, v in secs.items() if "validated details" in k.lower()), [])
    roles, problems = {}, []
    for head, rows in tables(sec2):
        low = [c.lower() for c in head]
        ri = next((i for i, c in enumerate(low) if re.match(r"roles?\b", c)), None)
        si = next((i for i, c in enumerate(low) if re.match(r"(?:text |font )?sizes?\b", c)), None)
        if ri is None or si is None:
            continue
        ui = next((i for i, c in enumerate(low) if c.startswith("used")), None)
        for r in rows:
            if len(r) <= max(ri, si):
                continue
            pxs = [num(x) for x in PX.findall(r[si])]
            if not pxs:
                continue
            if not re.search(r"[A-Za-z]", r[ri]):
                problems.append(f"a roles table row with {', '.join(map(fmt, pxs))} has no role name")
                continue
            if ui is not None and (len(r) <= ui or not re.search(r"[A-Za-z]", r[ui])):
                problems.append(f"role '{r[ri]}' does not say what it is used for")
                continue
            use = r[ui] if ui is not None else ""
            if CATCH_ALL_ROLE.match(r[ri]) or CATCH_ALL_USE.search(use):
                problems.append(f"role '{r[ri]}' is a catch-all ('{use or r[ri]}'): "
                                "each role names one use, not whatever is left")
                continue
            if len(set(pxs)) > MAX_PX_PER_ROLE:
                problems.append(f"role '{r[ri]}' names {len(set(pxs))} sizes "
                                f"({', '.join(map(fmt, pxs))}); a role has at most {MAX_PX_PER_ROLE} "
                                "(a size and its phone size)")
                continue
            for p in pxs:
                roles.setdefault(p, []).append(r[ri])
    if not roles:
        raise Fail("docs/design-system.md section 2 ('## 2. ...') has no type roles table: "
                   "a markdown table whose header has a Role column and a Size column, with px "
                   "sizes such as '14px' in the Size column")
    exc, ignored = {}, []
    for c in exception_clauses(sec2, validated):
        pxs, why = clause_sizes(c)
        if pxs is None:
            ignored.append(f"exception clause '{c}' does not count as a named text size: it {why}")
            continue
        for p in pxs:
            exc.setdefault(p, []).append(c)
    extra = sorted(p for p in exc if p not in roles)
    if len(extra) > MAX_EXCEPTION_SIZES:
        problems.append(f"the exceptions name {len(extra)} sizes that no role names "
                        f"({', '.join(map(fmt, extra))}); at most {MAX_EXCEPTION_SIZES} are allowed: "
                        "fold the rest into roles or name new roles. " + HOW_TO_NAME)
    if len(roles) > MAX_ROLE_SIZES:
        problems.append(f"the roles table names {len(roles)} sizes; at most {MAX_ROLE_SIZES} are allowed")
    total = set(roles) | set(exc)
    if len(total) > MAX_NAMED_SIZES:
        problems.append(f"the design system names {len(total)} text sizes "
                        f"({', '.join(map(fmt, sorted(total)))}); at most {MAX_NAMED_SIZES} are allowed")
    if problems:
        raise Fail("; ".join(problems))
    return roles, exc, ignored


def all_named(root):
    roles, exc, _ = named_sizes(root)
    return set(roles) | set(exc)


# ------------------------------------------------------------ page style

def page_css_files(root):
    d = os.path.join(root, "templates", "page-kit")
    if not os.path.isdir(d):
        raise Fail("templates/page-kit/ does not exist")
    files = sorted(os.path.join(d, f) for f in os.listdir(d)
                   if f.endswith(".css") and f != "sheet.css" and os.path.isfile(os.path.join(d, f)))
    if not any(os.path.basename(f) == "kit.css" for f in files):
        raise Fail("templates/page-kit/kit.css does not exist")
    return files


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


DECL = re.compile(r"(?<![\w-])(font-size|font)\s*:\s*([^;{}]+)", re.I)
VAR_DEF = re.compile(r"(?<![\w-])(--[\w-]+)\s*:\s*([^;{}]+)")
GLOBAL = {"inherit", "initial", "unset", "revert", "revert-layer"}
NEUTRAL = {"100%", "1em"}
SIZE_TOKEN = re.compile(r"^(?:\d*\.?\d+(?:px|em|rem|%|pt|pc|vw|vh|vmin|vmax|ex|ch|cm|mm|in|q|cqw|cqi)|"
                        r"xx-small|x-small|small|medium|large|x-large|xx-large|xxx-large|smaller|larger|"
                        r"(?:var|calc|clamp|min|max)\(.*)$", re.I)


def check_value(value, where, named, var_defs, problems, seen=None):
    """value is a font-size value. Every size in it must be a named px size."""
    v = re.sub(r"!\s*important", "", value, flags=re.I).strip()
    seen = seen or set()
    if v.lower() in GLOBAL or v.lower() in NEUTRAL:
        return
    for name in re.findall(r"var\(\s*(--[\w-]+)", v):
        if name in seen:
            continue
        seen.add(name)
        if name not in var_defs:
            problems.append(f"{where}: font size uses {name}, which no page style defines")
        for d in var_defs.get(name, []):
            check_value(d, f"{where} via {name}", named, var_defs, problems, seen)
    rest = re.sub(r"var\([^)]*\)", "", v)
    pxs = [num(x) for x in PX.findall(rest)]
    for p in pxs:
        if p not in named:
            problems.append(f"{where}: font size {fmt(p)} is not a size the design system names")
    other = re.sub(PX, "", rest)
    other = re.sub(r"\b(calc|clamp|min|max)\b|[()+\-*/,\s]", " ", other).split()
    if other:
        problems.append(f"{where}: font size '{value.strip()}' is not a px size "
                        f"({' '.join(other)}); only named px sizes, inherit or 100%/1em are allowed")


def shorthand_size(value):
    """The size part of a font shorthand, or None for a global keyword."""
    v = re.sub(r"!\s*important", "", value, flags=re.I).strip()
    if v.lower() in GLOBAL:
        return None
    v = re.sub(r"(['\"]).*?\1", " ", v)
    for tok in v.split():
        if SIZE_TOKEN.match(tok.split("/")[0]):
            return tok.split("/")[0]
    return ""


def scan(root):
    """Return (problems, found) for the shared page style. found lists every
    (file, size value) read, so a test can tell an empty style from a clean one."""
    named = all_named(root)
    files = page_css_files(root)
    texts = {f: strip_comments(read(f)) for f in files}
    var_defs = {}
    for t in texts.values():
        for name, val in VAR_DEF.findall(t):
            var_defs.setdefault(name, []).append(val)
    problems, found = [], []
    for f, t in texts.items():
        for prop, val in DECL.findall(t):
            where = f"{rel(root, f)} ({prop}:{val.strip()[:60]})"
            if prop.lower() == "font":
                size = shorthand_size(val)
                if size is None:
                    continue
                if size == "":
                    problems.append(f"{where}: font shorthand without a readable size")
                    continue
                val = size
            found.append((f, val.strip()))
            check_value(val, where, named, var_defs, problems)
    return problems, found
