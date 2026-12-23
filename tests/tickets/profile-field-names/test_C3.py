"""C3: the capitalised form builds as before, and the snake_case form builds
the same page.

The example profiles of docs/examples/groundline-profiles/ (invented
companies, capitalised keys) are copied twice to a temp folder, changing
only the frontmatter keys:
  cap/    each key written as its contract name ("Name", "AI-native",
          "Talk/Implement", ...), as the examples store them;
  snake/  each key written in snake_case (name, ai_native, talk_implement,
          threat_score, last_updated, group_rationale, evidence_sources, ...),
          quoting and values unchanged.
Asserts:
 1. `scripts/render-profiles.py cap <cap.html>` exits 0 with no
    "CANNOT BUILD", and `skills/weekly-digest/digest_check.py parity
    <cap profile> --rendered <cap.html> --view <file name without .md>`
    passes for every profile (the capitalised form keeps building).
 2. `scripts/render-profiles.py snake <snake.html>` exits 0 with no
    "CANNOT BUILD", and snake.html is byte for byte cap.html.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CONTRACT = ["Name", "AI-native", "Category", "Evidence sources", "Last updated", "LinkedIn", "Talk/Implement",
            "Threat score", "Group", "Group rationale", "Tracked Employees", "Website", "Deals lost", "Real threat",
            "Latest signal on", "Latest signal", "Latest signal graded"]


def snake(k):
    return re.sub(r"[^a-z0-9]+", "_", k.lower()).strip("_")


CANON = {snake(c): c for c in CONTRACT}


def rekey(text, to_snake):
    lines = text.split("\n")
    if lines[0].strip() != "---":
        return text
    i = 1
    while i < len(lines) and lines[i].strip() != "---":
        m = re.match(r'^("?)([^":\n]+)("?)(\s*:.*)$', lines[i])
        if m:
            k = m.group(2).strip()
            new = snake(k) if to_snake else CANON.get(snake(k), k)
            lines[i] = m.group(1) + new + m.group(3) + m.group(4)
        i += 1
    return "\n".join(lines)


def run(cmd, cwd):
    p = subprocess.run([sys.executable, "-I", "-B"] + cmd, capture_output=True, text=True, timeout=180, cwd=cwd)
    return p.returncode, p.stdout + p.stderr


def short(t):
    t = t.strip()
    return t if len(t) < 600 else t[:600] + " ..."


def main():
    if len(sys.argv) != 2:
        print("usage: test_C3.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    render = os.path.join(root, "scripts", "render-profiles.py")
    check = os.path.join(root, "skills", "weekly-digest", "digest_check.py")
    src = os.path.join(root, "docs", "examples", "groundline-profiles")
    for p in (render, check, src):
        if not os.path.exists(p):
            print(f"FAIL\n- no {p}")
            return 1
    names = sorted(n for n in os.listdir(src) if n.endswith(".md"))
    if not names:
        print(f"FAIL\n- no profile in {src}")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        pages = {}
        for form in ("cap", "snake"):
            folder = os.path.join(tmp, form)
            os.makedirs(folder)
            for n in names:
                with open(os.path.join(src, n), encoding="utf-8") as f:
                    text = f.read()
                with open(os.path.join(folder, n), "w", encoding="utf-8") as f:
                    f.write(rekey(text, form == "snake"))
            out = os.path.join(tmp, form + ".html")
            code, txt = run([render, folder, out], tmp)
            if code != 0 or "CANNOT BUILD" in txt or not os.path.isfile(out):
                errors.append(f"{form}: render-profiles.py exits {code}: {short(txt)}")
                print(f"FAIL {form}: builds")
                continue
            print(f"PASS {form}: builds")
            with open(out, encoding="utf-8") as f:
                pages[form] = f.read()
            if form != "cap":
                continue
            bad = []
            for n in names:
                code, txt = run([check, "parity", os.path.join(folder, n), "--rendered", out, "--view", n[:-3]], tmp)
                if code != 0:
                    bad.append(n[:-3])
                    errors.append(f"{form}: parity fails for {n[:-3]}: {short(txt)}")
            print(("FAIL" if bad else "PASS") + f" {form}: parity on every view")
        if "cap" in pages and "snake" in pages:
            same = pages["cap"] == pages["snake"]
            if not same:
                errors.append("the snake_case profiles build a page that differs from the capitalised one")
            print(("PASS" if same else "FAIL") + " snake_case page is byte for byte the capitalised page")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
