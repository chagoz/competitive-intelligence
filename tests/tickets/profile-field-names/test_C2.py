"""C2: a folder that mixes key forms builds with every profile present.

Six invented profiles, in item form, are written to one temp folder. Three
keep the capitalised field names of docs/data-contract.md (two quoted,
"Name": "...", one plain, Name: ...); three use the snake_case form (name:,
ai_native:, threat_score:, talk_implement:, last_updated:, group_rationale:),
one of them quoted ("name": "...").

  Brackenholt         capitalised, quoted   threat 5, Implement
  Corvane Analytics   snake_case            threat 4, Talk
  Dunmarrow           capitalised, plain    threat 3, Implement
  Esklund Partners    snake_case, quoted    threat 3, Talk
  Fallowmere          capitalised, quoted   threat 2, Talk
  Gristwold           snake_case            threat 1, Implement

`scripts/render-profiles.py <folder> <out.html>` must:
 1. exit 0, print no "CANNOT BUILD", and print "6 profiles";
 2. say "6 competitors followed" on the hub, with the counts 2 High,
    2 Moderate and 2 Low threat;
 3. draw one hub row per profile, holding its name linked to #<file name>,
    its category, "<Level> threat <n>" and its group, and no row reading
    "Not scored";
 4. draw one view per profile (data-view="<file name>") holding its name,
    its Talk or Implement, "<Level> threat <n>", "Last scan <d Mon yyyy>",
    and its category, AI-native and group rationale values.
Exit 0 pass, 1 fail.
"""
import os
import re
import subprocess
import sys
import tempfile

# name, file key, form, threat, ti, group, last updated, (date as drawn)
PROFILES = [
    ("Brackenholt", "brackenholt", "quoted", 5, "Implement", "1 · Direct", "2026-11-28", "28 Nov 2026"),
    ("Corvane Analytics", "corvane-analytics", "snake", 4, "Talk", "2 · Adjacent", "2026-11-21", "21 Nov 2026"),
    ("Dunmarrow", "dunmarrow", "plain", 3, "Implement", "3 · Partners and influencers", "2026-11-14", "14 Nov 2026"),
    ("Esklund Partners", "esklund-partners", "snake_q", 3, "Talk", "4 · Emerging and niche", "2026-11-07", "7 Nov 2026"),
    ("Fallowmere", "fallowmere", "quoted", 2, "Talk", "5 · Alternatives", "2026-10-31", "31 Oct 2026"),
    ("Gristwold", "gristwold", "snake", 1, "Implement", "2 · Adjacent", "2026-10-24", "24 Oct 2026"),
]


def level(n):
    return "High" if n >= 4 else ("Moderate" if n == 3 else "Low")


def snake(k):
    return re.sub(r"[^a-z0-9]+", "_", k.lower()).strip("_")


def facts(p):
    name, key, form, score, ti, group, up, _ = p
    return [("Name", name), ("AI-native", "AI-native mark of %s" % name), ("Category", "Invented category of %s" % name),
            ("Evidence sources", "Newsroom"), ("Last updated", up), ("Talk/Implement", ti), ("Threat score", str(score)),
            ("Group", group), ("Group rationale", "Invented rationale for %s" % name),
            ("Website", "https://%s.example" % key)]


def profile(p):
    name, key, form, score, ti, group, up, _ = p
    out = ["---"]
    for k, v in facts(p):
        kk = snake(k) if form.startswith("snake") else k
        if form in ("quoted", "snake_q"):
            out.append('"%s": %s' % (kk, v if k == "Threat score" else '"%s"' % v))
        else:
            out.append("%s: %s" % (kk, v))
    out.append("---")
    body = """
## 🧭 What they are

{name} is an invented company used only in this test.

## 🔄 What changed

### {name} moved on supplier checks
An invented move, scored {score}.

- Read: {up}
- Dated: {up}
- Threat: {lvl} {score}/5
- Talk/Implement: {ti}
- Origin: Self-declared
- Certainty: Confirmed
- Sources: [{name} newsroom](https://{key}.example/news)
""".format(name=name, score=score, up=up, lvl=level(score), ti=ti, key=key)
    return "\n".join(out) + "\n" + body


def view(page, key):
    m = re.search(r'<div class="view" data-view="%s"' % re.escape(key), page)
    if not m:
        return None
    n = re.search(r'<div class="view" data-view="', page[m.end():])
    return page[m.start():m.end() + n.start()] if n else page[m.start():]


def short(t):
    t = t.strip()
    return t if len(t) < 600 else t[:600] + " ..."


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    script = os.path.join(root, "scripts", "render-profiles.py")
    if not os.path.isfile(script):
        print("FAIL\n- no scripts/render-profiles.py")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        folder = os.path.join(tmp, "profiles")
        os.makedirs(folder)
        for p in PROFILES:
            with open(os.path.join(folder, p[1] + ".md"), "w", encoding="utf-8") as f:
                f.write(profile(p))
        out = os.path.join(tmp, "out.html")
        r = subprocess.run([sys.executable, "-I", "-B", script, folder, out], capture_output=True, text=True,
                           timeout=120, cwd=tmp)
        txt = r.stdout + r.stderr
        if r.returncode != 0 or "CANNOT BUILD" in txt or not os.path.isfile(out):
            print("FAIL mixed folder: does not build")
            print(f"FAIL\n- render-profiles.py on the mixed folder exits {r.returncode}: {short(txt)}")
            return 1
        if "6 profiles" not in txt:
            errors.append(f"render-profiles.py does not report 6 profiles: {short(txt)}")
        page = open(out, encoding="utf-8").read()
        hub = view(page, "home") or ""
        if not hub:
            errors.append("the page has no hub view (data-view=\"home\")")
        if "6 competitors followed" not in hub:
            errors.append("the hub does not say 6 competitors followed")
        for lv in ("High", "Moderate", "Low"):
            if not re.search(r"<b>2</b>%s threat" % lv, hub):
                errors.append(f"the hub does not count 2 {lv} threat")
        rows = re.findall(r"(?s)<tr>.*?</tr>", hub)
        if any("Not scored" in row for row in rows):
            errors.append("a hub row reads Not scored")
        for p in PROFILES:
            name, key, form, score, ti, group, up, drawn = p
            th = "%s threat %d" % (level(score), score)
            mine = [row for row in rows if 'href="#%s">%s</a>' % (key, name) in row]
            if len(mine) != 1:
                errors.append(f"{name} ({form}): {len(mine)} hub rows linked to #{key}, not 1")
            else:
                for w in ("Invented category of %s" % name, th, group):
                    if w not in mine[0]:
                        errors.append(f"{name} ({form}): the hub row does not show {w!r}")
            v = view(page, key)
            if v is None:
                errors.append(f"{name} ({form}): no view data-view=\"{key}\"")
                print(f"FAIL {name} ({form})")
                continue
            before = len(errors)
            for w in ('<p class="t52">%s</p>' % name, ti, th, "Last scan " + drawn, "Invented category of %s" % name,
                      "AI-native mark of %s" % name, "Invented rationale for %s" % name):
                if w not in v:
                    errors.append(f"{name} ({form}): the view does not show {w!r}")
            print(("PASS" if len(errors) == before else "FAIL") + f" {name} ({form})")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
