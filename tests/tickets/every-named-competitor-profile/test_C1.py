"""C1: scripts/check-data.py names every listed competitor that has no profile.

Runs `python3 -I -B scripts/check-data.py <data folder>` from <pr_root> on
data folders built in a temp folder: the six file stores with their header
rows, profiles/, a competitor-list.md laid out as the your-workspace/
template is, and the profiles each case names. Every name is invented.

The competitor list holds, under its group headings (`### 1 · Direct
competitors` to `### To sort`, inside `## Your groups`): Brightmesh,
"Kolvo (AI-native)", Sorrelwick, "Tallowby / ERP with modules" and Pellwick
Labs. Bullets that are not listed competitors: the template's "What to
capture per company" bullets, Quorrel under an `### AI-native flag` heading,
Drizzleform under `## Not competitors`, Vantrello in `## Corrections log`.

Profiles: Sorrelwick has one by frontmatter Name only (file swk.md, Name
written SORRELWICK, so the match is case-insensitive); Tallowby / ERP with
modules by file name only (tallowby-erp-with-modules.md, Name: Tallowby);
Pellwick Labs by both.

- Two missing (Brightmesh, Kolvo): exactly one line starts with NO PROFILE;
  it holds the count 2, Brightmesh and Kolvo, not "(AI-native)", and no
  name that has a profile or is not listed.
- All present: no NO PROFILE line, and the exit code is the same as with
  two missing (the line is not a fault). It is 0: the folder is well shaped.
- Two other missing (Kolvo, Tallowby / ERP with modules): one NO PROFILE
  line, count 2, Kolvo and Tallowby named, Brightmesh not.
- The blank template list and an empty profiles/: no NO PROFILE line.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CSV_HEADERS = {
    "evidence-registry.csv": "Source,Check frequency,Company,Last checked,Notes,Priority,Source URL,Source type",
    "employee-list.csv": "Name,Company,Role,Seniority score,LinkedIn activity score,Combined score,LinkedIn URL,Last reviewed",
    "digest-impact.csv": ("Digest,Actions,Actions logged,Age at read (days),All-time comment reactions (read layer),"
                          "All-time commenters,All-time distinct reactors,All-time page comments (read layer),"
                          "All-time page views (read layer),All-time reactions (Slack),All-time reactors,All-time read on,"
                          "All-time replies (Slack),All-time viewers (read layer),Channel,Commenters,Date posted,"
                          "Emoji breakdown,Link to digest,Measurement status,Read-layer views 1 week,Read-layer views 24h,"
                          "Page comments 1 week,Page comments 24h,Reactions 1 week,Reactions 24h,Reactors,"
                          "Slack message link,Thread replies,Total page comments,Total reactions"),
    "digest-actions.csv": "Action,Type,Surface,Section,Person,Raised,Link,Status,Outcome,Digest",
    "read-layer-addresses.csv": "Output,Edition,Read layer,Address,Published on",
    "topic-log.csv": "Run date,Topic,Results,Found,Signals,Picked,Sources,Cause,Operator choice",
}

HEAD = """# Competitor List

*The list of competitors you track, organised by group.*

---

## What to capture per company

- **Name and category**, what they actually sell, in your own words
- **Group rationale**, one line, specific to why this company sits in this group
- **Website**, and the date it was last checked

---

## Your groups

"""

FILLED = HEAD + """### 1 · Direct competitors

- Brightmesh
- Kolvo (AI-native)

### 2 · Adjacent competitors

- Sorrelwick

### 3 · Partners and influencers


### 4 · Emerging and niche


### 5 · Alternatives buyers already use

- Tallowby / ERP with modules

### To sort

*Names you gave at setup and have not placed yet.*

- Pellwick Labs

### AI-native flag

- Kolvo
- Quorrel

---

## Not competitors

- Drizzleform, 2026-10-12

---

## Corrections log

- Vantrello, 2026-11-02: removed, a misspelling of Brightmesh

---
"""

BLANK = HEAD + """### 1 · Direct competitors


### 2 · Adjacent competitors


### 3 · Partners and influencers


### 4 · Emerging and niche


### 5 · Alternatives buyers already use


### To sort

*Names you gave at setup and have not placed yet.*


---

## Not competitors


---

## Corrections log

---
"""


def profile(name, group):
    return f"""---
Name: {name}
AI-native: No
Category: Invented company for this test
Evidence sources: Website
Last updated: 2026-12-01
LinkedIn: none
Talk/Implement: Talk
Threat score: 2
Group: {group}
Group rationale: Invented for this test
Tracked Employees: none
Website: none
---

# {name}

## What they are

An invented company used only to test the data check.
"""


PROFILES = {
    "brightmesh": ("profiles/brightmesh.md", profile("Brightmesh", "1 · Direct competitors")),
    "kolvo": ("profiles/kolvo.md", profile("Kolvo", "1 · Direct competitors")),
    "sorrelwick": ("profiles/swk.md", profile("SORRELWICK", "2 · Adjacent competitors")),
    "tallowby": ("profiles/tallowby-erp-with-modules.md", profile("Tallowby", "5 · Alternatives")),
    "pellwick": ("profiles/pellwick-labs.md", profile("Pellwick Labs", "4 · Emerging and niche")),
}

NEVER_NAMED = ["Sorrelwick", "Pellwick", "Quorrel", "Drizzleform", "Vantrello", "Name and category",
               "Group rationale", "(AI-native)"]

_count = [0]


def data_folder(scratch, clist, keys):
    _count[0] += 1
    d = os.path.join(scratch, f"data{_count[0]}")
    os.makedirs(os.path.join(d, "profiles"))
    for name, header in CSV_HEADERS.items():
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            f.write(header + "\n")
    files = {"competitor-list.md": clist}
    files.update(dict(PROFILES[k] for k in keys))
    for rel, text in files.items():
        with open(os.path.join(d, rel), "w", encoding="utf-8") as f:
            f.write(text)
    return d


def check(root, data):
    script = os.path.join(root, h.CHECK_DATA)
    if not os.path.isfile(script):
        raise h.Fail(f"{h.CHECK_DATA} is missing")
    return h.run([sys.executable, "-I", "-B", script, data], root)


def no_profile_lines(out):
    return [l.strip() for l in (out or "").splitlines() if l.lstrip().startswith("NO PROFILE")]


def missing_case(out, what, want, not_want):
    errors = []
    lines = no_profile_lines(out)
    if len(lines) != 1:
        errors.append(f"check-data.py on {what} prints {len(lines)} line(s) starting NO PROFILE; it must print "
                      "exactly one:\n" + h.short(out))
        if not lines:
            return errors
    line = lines[0]
    if not re.search(rf"(?<![\d.]){len(want)}(?![\d.])", line):
        errors.append(f"the NO PROFILE line on {what} does not give the count {len(want)}: {line}")
    for n in want:
        if n.lower() not in line.lower():
            errors.append(f"the NO PROFILE line on {what} does not name {n}: {line}")
    for n in not_want:
        if n.lower() in line.lower():
            errors.append(f"the NO PROFILE line on {what} names '{n}', which is not a listed competitor without "
                          f"a profile (a parenthetical is not part of the name): {line}")
    return errors


def run(root, scratch):
    errors = []
    all_keys = list(PROFILES)

    code_all, out_all = check(root, data_folder(scratch, FILLED, all_keys))
    if no_profile_lines(out_all):
        errors.append("check-data.py prints a NO PROFILE line when every listed competitor has a profile (by "
                      "frontmatter Name, case aside, or by file name): " + no_profile_lines(out_all)[0])
    if code_all != 0:
        errors.append(f"check-data.py exits {code_all} on a well-shaped folder where every listed competitor has "
                      "a profile; it must exit 0:\n" + h.short(out_all))

    keys = [k for k in all_keys if k not in ("brightmesh", "kolvo")]
    code, out = check(root, data_folder(scratch, FILLED, keys))
    errors += missing_case(out, "a list where Brightmesh and Kolvo have no profile", ["Brightmesh", "Kolvo"],
                           NEVER_NAMED + ["Tallowby"])
    if code != code_all:
        errors.append(f"check-data.py exits {code} when Brightmesh and Kolvo have no profile and {code_all} when "
                      "every profile is there; a NO PROFILE line is not a fault and leaves the exit code as it is")

    keys = [k for k in all_keys if k not in ("kolvo", "tallowby")]
    code, out = check(root, data_folder(scratch, FILLED, keys))
    errors += missing_case(out, "a list where Kolvo and Tallowby / ERP with modules have no profile",
                           ["Kolvo", "Tallowby"], NEVER_NAMED + ["Brightmesh"])
    if code != code_all:
        errors.append(f"check-data.py exits {code} when Kolvo and Tallowby have no profile and {code_all} when "
                      "every profile is there; a NO PROFILE line is not a fault")

    code, out = check(root, data_folder(scratch, BLANK, []))
    if no_profile_lines(out):
        errors.append("check-data.py prints a NO PROFILE line on the blank template list with no profile: "
                      + no_profile_lines(out)[0])
    if code != 0:
        errors.append(f"check-data.py exits {code} on the blank template list with an empty profiles/; it must "
                      "exit 0:\n" + h.short(out))
    return errors


if __name__ == "__main__":
    h.main(run)
