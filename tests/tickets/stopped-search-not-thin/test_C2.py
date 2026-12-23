"""C2: the sheet check fails a sheet whose health line names a stopped
research pass.

Runs <pr_root>/skills/weekly-digest/digest_check.py in sheet mode on
invented sheets written to a temp folder (invented names only):
- a well-formed sheet with health line "4 signals found, 1 December to
  7 December. Thin run: 2 groups not read." passes (exit 0);
- the same sheet with the Thin reason "a research pass that stopped early",
  "the search stopped early" or "search stopped before the end" fails
  (non-zero exit), with an error line that mentions the stop.
Exit 0 pass, 1 fail.
"""
import os
import subprocess
import sys
import tempfile

HEAD = "4 signals found, 1 December to 7 December. Thin run: "
GOOD = "2 groups not read."
BAD = ["a research pass that stopped early.",
       "the search stopped early.",
       "search stopped before the end."]


def candidate(letter, claim, url):
    return (f"**{letter}. {claim}**\n\n"
            "**Event date:** 3 December *inside the window.*  \n"
            "**Score:** 🔧 Implement · 🔴 High 4/5  \n"
            "**Why it matters:** It moves the market example.  \n"
            "**Why this one:** It gives readers a claim to use this week.  \n"
            f"**Source:** [Self-declared] {url}  \n")


def sheet(reason):
    parts = [
        "**🎯 Pick three signals to lead digest #12.**",
        HEAD + reason,
        "",
        candidate("A", "Example Co launched an invented billing tool", "https://example.com/a"),
        "---",
        "",
        candidate("B", "Sample Ltd opened an invented office", "https://example.org/b"),
        "---",
        "",
        candidate("C", "Demo Inc shipped an invented report", "https://example.net/c"),
        "---",
        "",
        candidate("D", "Example Co hired an invented lead", "https://example.com/d"),
        "**Which three lead the digest?**",
        "",
        "Details: reply details for the full readout.",
    ]
    return "\n".join(parts) + "\n"


def run(script, root, tmp, name, text):
    path = os.path.join(tmp, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script, "sheet", path],
                           capture_output=True, text=True, timeout=20, cwd=tmp)
    except subprocess.TimeoutExpired:
        return None, "timeout"
    return p.returncode, p.stdout + p.stderr


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    script = os.path.join(root, "skills", "weekly-digest", "digest_check.py")
    if not os.path.isfile(script):
        print(f"FAIL: no {script}")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        code, out = run(script, root, tmp, "good.md", sheet(GOOD))
        if code != 0:
            errors.append(f"well-formed sheet should pass, got exit {code}:\n{out}")
        for n, reason in enumerate(BAD, 1):
            code, out = run(script, root, tmp, f"bad{n}.md", sheet(reason))
            if code == 0 or code is None:
                errors.append(f"sheet naming '{reason}' should fail, got exit {code}")
                continue
            msgs = [l for l in out.splitlines() if l.startswith("- ")]
            if not any("stop" in l.lower() for l in msgs):
                errors.append(f"sheet naming '{reason}' failed without an error line about the stopped pass:\n{out}")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
