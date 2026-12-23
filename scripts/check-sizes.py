#!/usr/bin/env python3
"""Check that the page kit's styles use only the text sizes the design system names.

Usage:
  python3 scripts/check-sizes.py [<root>]

<root> is a repo copy (default: the current folder). The named sizes are read
from <root>/docs/design-system.md, section 2, never from a list in this script:
  - every px value in the Size column of the type roles table (a table whose
    header has a Role and a Size column);
  - every px value on the section's "Exceptions:" line ("10/11px" names both).
The styles are every .css file in <root>/templates/page-kit/ except sheet.css,
which styles the internal component sheet, not published pages.

Every font-size value, and the size in every font shorthand, must be a named
px size. var(--x) is followed to its definition. inherit, initial, unset,
revert, 100% and 1em add no size and are allowed.

Prints one line per fault, starting with FAIL, then a summary line. Exit 0
when every size is named, 1 otherwise, 2 when a file cannot be read.
Standard library only.
"""
import os
from decimal import Decimal
import re
import sys

NEUTRAL = {"inherit", "initial", "unset", "revert", "100%", "1em"}
PX = re.compile(r"(\d+(?:\.\d+)?)px")


def px_values(text):
    """px sizes in a piece of text; '10/11px' names 10px and 11px."""
    out = []
    for m in re.finditer(r"(\d+)/(\d+)px", text):
        out += [m.group(1), m.group(2)]
    text = re.sub(r"\d+/\d+px", " ", text)
    return out + [m.group(1) for m in PX.finditer(text)]


def section_two(doc):
    m = re.search(r"^## 2\..*?$(.*?)(?=^## \d)", doc, re.S | re.M)
    return m.group(1) if m else ""


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def named_sizes(doc):
    sec = section_two(doc)
    sizes = set()
    lines = sec.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("|"):
            head = [c.lower() for c in cells(line)]
            size_col = next((k for k, c in enumerate(head) if c.startswith("size")), None)
            if "role" in head and size_col is not None:
                i += 2  # skip the header and its |---| line
                while i < len(lines) and lines[i].strip().startswith("|"):
                    row = cells(lines[i])
                    if size_col < len(row):
                        sizes.update(px_values(row[size_col]))
                    i += 1
                continue
        if re.match(r"\s*\**\s*exceptions?\s*:", line, re.I):
            sizes.update(px_values(line))
        i += 1
    return sizes


def strip_comments(css):
    """Drop comments, and empty every quoted string (content, url, family
    names), so a ';' or a size inside a string is never read as a rule."""
    css = re.sub(r"/\*.*?\*/", " ", css, flags=re.S)
    return re.sub(r"\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'", '""', css)


SIZE_WORDS = {"xx-small", "x-small", "small", "medium", "large", "x-large", "xx-large",
              "xxx-large", "smaller", "larger"}


def font_size_of_shorthand(value):
    """The size in a font shorthand: the first token that is a length, a
    var(), a calc() or a size keyword (a line height after '/' is not a size).
    Quoted family names are dropped first; a weight such as 600 has no unit."""
    value = re.sub(r"(\"[^\"]*\"|'[^']*')", " ", value)
    for token in value.split(","):
        for word in token.split():
            word = word.split("/")[0]
            if (re.fullmatch(r"[\d.]+[a-z%]+", word, re.I) or word.startswith(("var(", "calc("))
                    or word.lower() in SIZE_WORDS):
                return word
        break  # the size always comes before the first family name
    return value.strip()


def main(argv):
    root = argv[1] if len(argv) > 1 else "."
    doc_path = os.path.join(root, "docs", "design-system.md")
    kit = os.path.join(root, "templates", "page-kit")
    try:
        doc = open(doc_path, encoding="utf-8").read()
        files = sorted(f for f in os.listdir(kit) if f.endswith(".css") and f != "sheet.css")
        styles = {f: strip_comments(open(os.path.join(kit, f), encoding="utf-8").read()) for f in files}
    except OSError as e:
        print(f"cannot read: {e}")
        return 2
    named = named_sizes(doc)
    if not named:
        print("FAIL no text size is named in docs/design-system.md section 2 (roles table or Exceptions: line)")
        return 1
    variables = {}
    for css in styles.values():
        for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;}]+)", css):
            variables[m.group(1)] = m.group(2).strip()

    def resolve(v, depth=0):
        m = re.fullmatch(r"var\(\s*(--[\w-]+)\s*(?:,\s*(.+))?\)", v.strip())
        if not m or depth > 10:
            return v.strip()
        return resolve(variables.get(m.group(1), m.group(2) or v), depth + 1)

    faults = 0
    for name, css in styles.items():
        for m in re.finditer(r"([^{}]*)\{([^{}]*)\}", css):
            selector = " ".join(m.group(1).split())
            for decl in m.group(2).split(";"):
                if ":" not in decl:
                    continue
                prop, value = (s.strip() for s in decl.split(":", 1))
                prop = prop.lower()
                if prop == "font-size":
                    size = resolve(value)
                elif prop == "font":
                    value = resolve(value)
                    if value in NEUTRAL or re.fullmatch(r"[\w-]+", value):
                        continue  # a system keyword such as 'inherit' or 'menu'
                    size = resolve(font_size_of_shorthand(value))
                else:
                    continue
                size = size.replace("!important", "").strip()
                if size in NEUTRAL:
                    continue
                pm = re.fullmatch(r"(\d+(?:\.\d+)?)px", size, re.I)
                if pm and Decimal(pm.group(1)) in {Decimal(n) for n in named}:
                    continue
                faults += 1
                print(f"FAIL templates/page-kit/{name}: {selector} uses text size {size}, "
                      "not a size the design system names (docs/design-system.md section 2)")
    shown = ", ".join(f"{s}px" for s in sorted(named, key=Decimal))
    if faults:
        print(f"{faults} size fault(s); named sizes: {shown}")
        return 1
    print(f"Every text size in {len(styles)} page-kit style(s) is named ({shown})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
