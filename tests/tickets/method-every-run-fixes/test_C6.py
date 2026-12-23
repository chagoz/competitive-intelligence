"""C6 (S06): the pick sheet's fixed candidate fields have a place for the
certainty grade (on Source) and the score's anchor (on the Score line); the
template text in SKILL.md and the M17 check agree.

Reads, under <pr_root>:
- skills/weekly-digest/SKILL.md, Step 9: the candidate field bullet
  starting "- **Source**" names the certainty grade ("certainty", "grade",
  or both "Confirmed" and "Reported"); the bullet starting "- **Score**"
  names the anchor ("anchor").
- rules/language-guidelines.md, M17 (from "**M17." to the next rule or
  "---"): it ties the bar a full candidate passed to its anchor or its
  Score line ("anchor" or "score line").
Runs skills/weekly-digest/digest_check.py in sheet mode on an invented
sheet (temp folder, invented names) whose candidates carry a certainty
grade on Source and an anchor on the Score line: it passes (exit 0).
Exit 0 pass, 1 fail.
"""
import os
import re
import subprocess
import sys
import tempfile


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def bullet(text, start):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.startswith(start):
            out = [l]
            for n in lines[i + 1:]:
                if not n.strip() or n.lstrip().startswith("- ") or n.startswith("#"):
                    break
                out.append(n)
            return " ".join(" ".join(out).split())
    return None


def candidate(letter, claim, url, grade, anchor):
    return (f"**{letter}. {claim}**\n\n"
            "**Event date:** 3 December *inside the window.*  \n"
            f"**Score:** 🔧 Implement · 🔴 High 4/5 · {anchor}  \n"
            "**Why it matters:** It moves the market example.  \n"
            "**Why this one:** It gives readers a claim to use this week.  \n"
            f"**Source:** [Self-declared] {grade} {url}  \n")


def sheet():
    parts = [
        "**🎯 Pick three signals to lead digest #12.**",
        "4 signals found, 1 December to 7 December. Good run.",
        "",
        candidate("A", "Example Co launched an invented billing tool", "https://example.com/a", "✅ Confirmed", "theme watch: invented billing"),
        "---",
        "",
        candidate("B", "Sample Ltd opened an invented office", "https://example.org/b", "🟠 Reported", "proposed anchor: invented reach"),
        "---",
        "",
        candidate("C", "Demo Inc shipped an invented report", "https://example.net/c", "✅ Confirmed", "friction: invented manual checks"),
        "---",
        "",
        candidate("D", "Example Co hired an invented lead", "https://example.com/d", "🟠 Reported", "theme watch: invented billing"),
        "**🎯 Which three lead digest #12?**",
        "",
        "Any three. Reply with three letters.",
        "",
        'Details: reply "details" for the full readout of this run.',
    ]
    return "\n".join(parts) + "\n"


def main():
    if len(sys.argv) != 2:
        print("usage: test_C6.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    try:
        skill = read(root, "skills/weekly-digest/SKILL.md")
        lg = read(root, "rules/language-guidelines.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    m = re.search(r"(?ms)^### Step 9\b.*?(?=^### Step 10\b|\Z)", skill)
    step9 = m.group(0) if m else ""
    src = bullet(step9, "- **Source**")
    score = bullet(step9, "- **Score**")
    if src is None:
        errors.append("Step 9 has no '- **Source**' candidate field")
    elif not (re.search(r"certainty|grade", src, re.I) or ("Confirmed" in src and "Reported" in src)):
        errors.append(f"Step 9's Source field has no place for the certainty grade: '{src[:120]}'")
    if score is None:
        errors.append("Step 9 has no '- **Score**' candidate field")
    elif "anchor" not in score.lower():
        errors.append(f"Step 9's Score field has no place for the score's anchor: '{score[:120]}'")
    m = re.search(r"(?ms)^\*\*M17\..*?(?=^\*\*M\d|^---|\Z)", lg)
    if not m:
        errors.append("rules/language-guidelines.md has no M17 rule")
    elif not re.search(r"anchor|score line", m.group(0), re.I):
        errors.append("M17 does not tie the bar a full candidate passed to its anchor or Score line, so it disagrees with the six fields")
    script = os.path.join(root, "skills", "weekly-digest", "digest_check.py")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "sheet.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(sheet())
        try:
            p = subprocess.run([sys.executable, "-I", "-B", script, "sheet", path],
                               capture_output=True, text=True, timeout=20, cwd=tmp)
            if p.returncode != 0:
                errors.append(f"sheet check fails a sheet with certainty on Source and an anchor on Score, exit {p.returncode}:\n{p.stdout}{p.stderr}")
        except subprocess.TimeoutExpired:
            errors.append("sheet check timed out")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
