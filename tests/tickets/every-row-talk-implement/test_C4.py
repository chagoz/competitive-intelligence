"""C4: no story or profile page shows an empty Talk or Implement cell. A Partnership row carrying Implement is
drawn with Implement on the profile view (scripts/render-profiles.py: the latest-signal facts), and the Stories
page's Signals part, which the run draws from templates/story-template.md, shows every row's Talk or Implement,
company events included, never an empty cell.

Run: python3 -I -B tests/tickets/every-row-talk-implement/test_C4.py <pr_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

STORY_TEMPLATE = "templates/story-template.md"
TI = r"Talk/Implement|Talk or Implement"
ALWAYS = (r"\bnever\s+(?:left\s+)?(?:empty|blank|dropped|left out)\b|\b(?:every|each)\s+(?:listed\s+)?(?:row|signal)\b"
          r"|\b(?:company|corporate)\s+events?\b|\balways\b")


def profile_view(root, scratch):
    """Render a profile whose newest Signal history row is a Partnership carrying Implement; its view names the
    row as the latest signal and draws its Implement."""
    folder = os.path.join(scratch, "profiles")
    os.makedirs(folder)
    extra = ("Latest signal on: 2026-12-08\n"
             "Latest signal: They signed a partnership with a label printer, live for customers\n"
             "Latest signal graded: 🔧 Implement\n")
    body = h.frontmatter("cyclometric", "Cyclometric", extra) + """## 🔄 What changed

### Label printer partnership live
They signed a partnership with a label printer, and it runs for customers now.

- Talk/Implement: Implement
- Read: 2026-12-10

## 📈 Signal history

""" + h.NEW_HEADER + h.new_row("2026-12-08", "Partnership",
                                "They signed a partnership with a label printer, live for customers", "Implement", "",
                                "Label printer partnership live", read="2026-12-10")
    with open(os.path.join(folder, "cyclometric.md"), "w", encoding="utf-8") as f:
        f.write(body)
    out = os.path.join(scratch, "profiles.html")
    code, log = h.render(root, folder, out)
    if code != 0 or not os.path.isfile(out):
        return [f"render-profiles exits {code} on a profile whose latest row is a Partnership carrying Implement: "
                f"{h.short(log)}"]
    page = open(out, encoding="utf-8").read()
    m = re.search(r'data-view="cyclometric".*?(?=data-view="|\Z)', page, re.S)
    if not m:
        return ["render-profiles wrote no view for cyclometric"]
    view = m.group(0)
    errs = []
    dd = re.search(r"<dt>Latest signal graded</dt>\s*<dd>(.*?)</dd>", view, re.S)
    if not dd:
        errs.append("the cyclometric profile view has no Latest signal graded fact, though its latest row, a "
                    "Partnership, carries Implement: the view drops the row's Talk or Implement")
    elif "Implement" not in re.sub(r"<[^>]+>", "", dd.group(1)):
        errs.append(f"the cyclometric profile view draws Latest signal graded without Implement: {dd.group(1)[:200]}")
    return errs


def signals_part(root):
    """The Signals row of 'What the Stories page draws from it' in the story template."""
    text = h.read(root, STORY_TEMPLATE)
    sec = re.search(r"(?ms)^##\s+What the Stories page draws from it.*?(?=^##\s|\Z)", text)
    if not sec:
        raise h.Fail(f"{STORY_TEMPLATE} has no section 'What the Stories page draws from it'")
    rows = [l for l in sec.group(0).splitlines() if re.match(r"\s*\|\s*Signals\s*\|", l)]
    if not rows:
        raise h.Fail(f"{STORY_TEMPLATE}, What the Stories page draws from it, has no Signals row")
    return rows[0], sec.group(0)


def story_page(root):
    row, sec = signals_part(root)
    errs = []
    if not re.search(TI, row):
        errs.append(f"{STORY_TEMPLATE}: the Stories page's Signals part no longer lists Talk/Implement among what each "
                    f"signal shows: {row[:300]}")
    text = " ".join(sec.split())
    said = [s for s in re.split(r"(?<=[.!?])\s+|\s\|\s", text) if re.search(TI, s) and re.search(ALWAYS, s, re.I)]
    if not said:
        errs.append(f"{STORY_TEMPLATE}, What the Stories page draws from it: no sentence says each signal on the "
                    "Stories page shows its Talk or Implement, company events included, never an empty cell. Today a "
                    "company event row draws an empty cell there. Signals row: " + row[:300])
    return errs


def run(root, scratch):
    return profile_view(root, scratch) + story_page(root)


if __name__ == "__main__":
    h.main(run)
