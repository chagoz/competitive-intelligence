"""C1: a profile builds the Competitors page whatever form its field names take.

docs/data-contract.md (Fields per collection) names the Competitor Profiles
fields and allows "the same names in snake_case" as frontmatter keys. The
snake_case form of a name is the name in lower case, each run of characters
other than a-z and 0-9 written as one "_" ("Talk/Implement" -> talk_implement,
"AI-native" -> ai_native, "Threat score" -> threat_score).

Two invented profiles are written, each in four key forms, in a temp folder:
  quoted     "Name": "Quorrin Ledger"     (the capitalised form, as stored now)
  plain      Name: Quorrin Ledger
  snake      name: Quorrin Ledger, ai_native: ..., threat_score: 4
  snake_q    "name": "Quorrin Ledger", "ai_native": "..."
- Quorrin Ledger, item form (items with "- Read:" lines), every contract
  field plus Real threat, Deals lost, Latest signal on and Latest signal.
- Vellicott Works, prose form (no item lines).

For each form, `scripts/render-profiles.py <folder> <out.html>` is run on a
folder holding the two profiles, and must:
 1. exit 0 and print no "CANNOT BUILD";
 2. draw Quorrin Ledger's view (data-view="quorrin-ledger") with its name,
    "Implement", "High threat 4", "Last scan 30 Nov 2026", and the value of
    every field the item view draws: Category, AI-native, Group rationale,
    Real threat, Deals lost, Website, LinkedIn, Tracked employees, Latest
    signal on (as "12 November 2026"), Latest signal, Evidence sources;
 3. draw the hub row of Quorrin Ledger with its category, "High threat 4"
    and its group "2 · Adjacent", and of Vellicott Works with its category,
    "Low threat 2" and its group "4 · Emerging and niche";
 4. draw Vellicott Works' view (data-view="vellicott-works") with its name,
    "Talk", "Low threat 2", "Last scan 2 Dec 2026" and the values of its
    Category, AI-native, Group, Group rationale and Website;
 5. for every form other than quoted: Quorrin Ledger's view and the hub are
    byte for byte the same as for the quoted form.
Exit 0 pass, 1 fail.
"""
import os
import re
import subprocess
import sys
import tempfile

ITEM_FIELDS = [
    ("Name", "Quorrin Ledger"),
    ("AI-native", "Yes, agent-first since launch"),
    ("Category", "Invented supplier ledger platform"),
    ("Evidence sources", "Changelog, pricing page"),
    ("Last updated", "2026-11-30"),
    ("LinkedIn", "https://linkedin.example/company/quorrin-ledger"),
    ("Talk/Implement", "Implement"),
    ("Threat score", "4"),
    ("Group", "2 · Adjacent"),
    ("Group rationale", "Sells the same supplier checks to our finance buyers"),
    ("Tracked Employees", "Odessa Brightwater, Head of Product"),
    ("Website", "https://quorrin-ledger.example"),
    ("Real threat", "They answer supplier questionnaires before we are asked"),
    ("Deals lost", "2, both mid-size retailers this autumn"),
    ("Latest signal on", "2026-11-12"),
    ("Latest signal", "Shipped automatic questionnaire answers"),
]

ITEM_BODY = """
## 🧭 What they are

An invented supplier ledger for finance teams, about 80 people.

## 🔄 What changed

### Automatic questionnaire answers shipped
The answers now fill from the ledger without a person.

- Read: 2026-11-30
- Dated: 2026-11-12
- Threat: High 4/5
- Talk/Implement: Implement
- Origin: Self-declared
- Certainty: Confirmed
- Sources: [Quorrin changelog](https://quorrin-ledger.example/changelog)

## 📈 Signal history

| Date | Type | What happened | Talk/Implement | Threat | Source | Story | Read | Title |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-11-12 | Product | Shipped automatic questionnaire answers | Implement | 4 | changelog |  | 2026-11-30 | Automatic questionnaire answers shipped |
"""

PROSE_FIELDS = [
    ("Name", "Vellicott Works"),
    ("AI-native", "No, rules only"),
    ("Category", "Invented audit binder service"),
    ("Evidence sources", "Newsroom"),
    ("Last updated", "2026-12-02"),
    ("Talk/Implement", "Talk"),
    ("Threat score", "2"),
    ("Group", "4 · Emerging and niche"),
    ("Group rationale", "Small, but named twice by prospects"),
    ("Website", "https://vellicott-works.example"),
]

PROSE_BODY = """
## 🧭 What they are

An invented binder service that prints audit packs for small exporters.

## ⚔️ Where they touch us

They meet our buyers at the audit, never before it.
"""

FORMS = ("quoted", "plain", "snake", "snake_q")


def snake(k):
    return re.sub(r"[^a-z0-9]+", "_", k.lower()).strip("_")


def front(fields, form):
    out = ["---"]
    for k, v in fields:
        key = snake(k) if form.startswith("snake") else k
        number = k == "Threat score"
        if form in ("quoted", "snake_q"):
            out.append('"%s": %s' % (key, v if number else '"%s"' % v))
        else:
            out.append("%s: %s" % (key, v))
    out.append("---")
    return "\n".join(out) + "\n"


def write_folder(base, form):
    folder = os.path.join(base, form, "profiles")
    os.makedirs(folder)
    with open(os.path.join(folder, "quorrin-ledger.md"), "w", encoding="utf-8") as f:
        f.write(front(ITEM_FIELDS, form) + ITEM_BODY)
    with open(os.path.join(folder, "vellicott-works.md"), "w", encoding="utf-8") as f:
        f.write(front(PROSE_FIELDS, form) + PROSE_BODY)
    return folder


def build(root, folder, out):
    p = subprocess.run([sys.executable, "-I", "-B", os.path.join(root, "scripts", "render-profiles.py"), folder, out],
                       capture_output=True, text=True, timeout=120, cwd=os.path.dirname(folder))
    return p.returncode, (p.stdout + p.stderr)


def view(page, key):
    """The view div of key, up to the next view (or the end of the page)."""
    m = re.search(r'<div class="view" data-view="%s"' % re.escape(key), page)
    if not m:
        return None
    n = re.search(r'<div class="view" data-view="', page[m.end():])
    return page[m.start():m.end() + n.start()] if n else page[m.start():]


def hub_row(hub, name):
    for row in re.findall(r"(?s)<tr>.*?</tr>", hub):
        if ">%s</a>" % name in row:
            return row
    return None


def short(t):
    t = t.strip()
    return t if len(t) < 600 else t[:600] + " ..."


def check_form(errors, form, page):
    q = view(page, "quorrin-ledger")
    v = view(page, "vellicott-works")
    hub = view(page, "home")
    if q is None or v is None or hub is None:
        errors.append(f"{form}: the page has no view for %s" % ", ".join(
            n for n, x in (("quorrin-ledger", q), ("vellicott-works", v), ("home", hub)) if x is None))
        return None
    want_q = ['<p class="t52">Quorrin Ledger</p>', "Implement", "High threat 4", "Last scan 30 Nov 2026",
              "Invented supplier ledger platform", "Yes, agent-first since launch",
              "Sells the same supplier checks to our finance buyers",
              "They answer supplier questionnaires before we are asked", "2, both mid-size retailers this autumn",
              "quorrin-ledger.example", "https://linkedin.example/company/quorrin-ledger",
              "Odessa Brightwater, Head of Product", "12 November 2026", "Shipped automatic questionnaire answers",
              "Changelog, pricing page"]
    for w in want_q:
        if w not in q:
            errors.append(f"{form}: Quorrin Ledger's view does not show {w!r}")
    want_v = ['<p class="t52">Vellicott Works</p>', "Talk", "Low threat 2", "Last scan 2 Dec 2026",
              "Invented audit binder service", "No, rules only", "4 · Emerging and niche",
              "Small, but named twice by prospects", "vellicott-works.example"]
    for w in want_v:
        if w not in v:
            errors.append(f"{form}: Vellicott Works' view does not show {w!r}")
    for name, words in (("Quorrin Ledger", ["Invented supplier ledger platform", "High threat 4", "2 · Adjacent"]),
                        ("Vellicott Works", ["Invented audit binder service", "Low threat 2", "4 · Emerging and niche"])):
        row = hub_row(hub, name)
        if row is None:
            errors.append(f"{form}: the Competitors hub has no row for {name}")
            continue
        for w in words:
            if w not in row:
                errors.append(f"{form}: the hub row of {name} does not show {w!r}")
    return q, hub


def main():
    if len(sys.argv) != 2:
        print("usage: test_C1.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    if not os.path.isfile(os.path.join(root, "scripts", "render-profiles.py")):
        print("FAIL\n- no scripts/render-profiles.py")
        return 1
    errors, parts = [], {}
    with tempfile.TemporaryDirectory() as tmp:
        for form in FORMS:
            folder = write_folder(tmp, form)
            out = os.path.join(tmp, form, "out.html")
            code, txt = build(root, folder, out)
            if code != 0 or "CANNOT BUILD" in txt or not os.path.isfile(out):
                errors.append(f"{form}: render-profiles.py exits {code}: {short(txt)}")
                print(f"FAIL {form}: does not build")
                continue
            page = open(out, encoding="utf-8").read()
            before = len(errors)
            got = check_form(errors, form, page)
            if got:
                parts[form] = got
            print(("PASS" if len(errors) == before else "FAIL") + f" {form}: builds and shows every field")
        base = parts.get("quoted")
        for form in FORMS[1:]:
            if base and form in parts:
                same = parts[form] == base
                if not same:
                    errors.append(f"{form}: Quorrin Ledger's view or the hub differs from the quoted capitalised form")
                print(("PASS" if same else "FAIL") + f" {form}: same view and hub as the quoted form")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
