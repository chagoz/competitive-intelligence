"""C10 (S10): profile parity skips the rows, links and callouts of the parts
no read layer draws (Signal history, Working record), not only their
headings.

Runs <pr_root>/skills/weekly-digest/digest_check.py in parity mode on
invented files in a temp folder (invented names only):
- the source is a profile (frontmatter fields, then What they are, What
  changed with a ✅ callout and a link, Open questions, then a Signal
  history table with links and ✅ / 🟠 chips, and a Working record with a
  table, a link and a ⚠️ callout);
- the rendered page is a Claude Artifact profile view (`--view example-co`)
  with the fields in its <header> and only the drawn parts.
Asserts:
- that pair passes (exit 0);
- the same rendered page without the What changed callout and link fails
  (non-zero exit), so the drawn parts are still compared;
- a rendered page that drops a row from a table in a drawn part fails.
Exit 0 pass, 1 fail.
"""
import os
import subprocess
import sys
import tempfile

SOURCE = """---
name: Example Co
group: 1 Direct
website: https://example.com
latest_signal_on: 2026-11-03
latest_signal: They launched an invented billing tool
latest_signal_graded: Implement
---

## 🧭 What they are

Example Co is an invented billing company that sells to invented shops.

## 🔄 What changed

✅ **They launched an invented billing tool.** The tool is live for invented shops. [Example Co newsroom](https://example.com/news/billing)

| Plan | Price |
|---|---|
| Basic | 10 |

## ❓ Open questions

1. Who buys the invented tool?

## 📈 Signal history

| Date | Type | What happened | Talk/Implement | Threat | Source | Story | Read | Title |
|---|---|---|---|---|---|---|---|---|
| 2026-11-03 | Signal | They launched an invented billing tool | Implement | High 4/5 | `Self-declared` `✅ Confirmed` [newsroom](https://example.com/news/billing) | | 2026-11-05 | Billing tool launch |
| 2026-10 | Event | They ran an invented webinar | Talk | | `Self-declared` `🟠 Reported` [events](https://example.com/events) | | 2026-11-05 | Invented webinar |

## 🗃️ Working record

### Older claims

| Date | Claim | Source |
|---|---|---|
| 2026-06-01 | They said invented things | [old page](https://example.com/old) |

⚠️ An invented closed decision, kept as history.
"""

HEADER = """<header><h1>Example Co</h1><p>group 1 Direct</p>
<p><a href="https://example.com">https://example.com</a></p>
<p>latest_signal_on 2026-11-03</p><p>They launched an invented billing tool</p><p>Implement</p></header>"""

CALLOUT = """<aside class="callout closed"><p>✅ <strong>They launched an invented billing tool.</strong> The tool is live for invented shops. <a href="https://example.com/news/billing">Example Co newsroom</a></p></aside>"""

TABLE = """<table><tr><th>Plan</th><th>Price</th></tr>{rows}</table>"""


def rendered(callout=True, rows=True):
    body = [
        HEADER,
        "<h2>🧭 What they are</h2>",
        "<p>Example Co is an invented billing company that sells to invented shops.</p>",
        "<h2>🔄 What changed</h2>",
        CALLOUT if callout else "<p>The tool is live for invented shops.</p>",
        TABLE.format(rows="<tr><td>Basic</td><td>10</td></tr>" if rows else ""),
        "<h2>❓ Open questions</h2>",
        "<ol><li>Who buys the invented tool?</li></ol>",
    ]
    return ('<div><section class="view" id="v-hub"><ul id="list"></ul></section>'
            '<section class="view" id="v-example-co">' + "\n".join(body) + "</section></div>\n")


def run(script, tmp, name, page):
    src = os.path.join(tmp, "profile.md")
    with open(src, "w", encoding="utf-8") as f:
        f.write(SOURCE)
    out = os.path.join(tmp, name)
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script, "parity", src, "--rendered", out,
                            "--view", "example-co"],
                           capture_output=True, text=True, timeout=20, cwd=tmp)
    except subprocess.TimeoutExpired:
        return None, "timeout"
    return p.returncode, p.stdout + p.stderr


def main():
    if len(sys.argv) != 2:
        print("usage: test_C10.py <pr_root>")
        return 1
    root = os.path.abspath(sys.argv[1])
    script = os.path.join(root, "skills", "weekly-digest", "digest_check.py")
    if not os.path.isfile(script):
        print(f"FAIL: no {script}")
        return 1
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        code, out = run(script, tmp, "good.html", rendered())
        if code != 0:
            errors.append(f"a page drawing every reader part should pass parity, got exit {code}:\n{out}")
        code, out = run(script, tmp, "nocallout.html", rendered(callout=False))
        if code == 0 or code is None:
            errors.append(f"a page missing a drawn callout and link should fail parity, got exit {code}")
        code, out = run(script, tmp, "norow.html", rendered(rows=False))
        if code == 0 or code is None:
            errors.append(f"a page missing a row of a drawn table should fail parity, got exit {code}")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
