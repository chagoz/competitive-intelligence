"""C2: the weekly digest write pass rebuilds and publishes the Competitors page
when the data folder lives in the Claude project.

Reads <pr_root>/skills/weekly-digest/SKILL.md. Phase 2 Step 4 (from the line
starting "### Step 4, write and read back" to the next heading) has a
sentence holding "render-profiles.py", "profiles page" or "Competitors page",
and "Claude project" (case aside). That Step 4 text, the paragraph opening
"**The read layer waits for the gate.**" and the paragraph opening
"**First, bring the store up to date.**" carry no exception for project-stored
data: no sentence there names the setup ("claude project", "on disk" or
"project tool") and also holds a skip phrase ("skip", "cannot run",
"can't run", "cannot be run", "not run", "by reading", "keep the old page",
"not publish"), after "never skip..." is taken out of the sentence.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

SETUP = re.compile(r"claude project|on disk|project tool", re.I)
SKIP = re.compile(r"skip|cannot run|can't run|cannot be run|not run|by reading|keep the old page|not publish", re.I)
NEVER = re.compile(r"never\s+(?:be\s+)?skip\w*", re.I)


def sentences(p):
    return [s for s in re.split(r"(?<=[.!?:;])\s+|\n", p) if s.strip()]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2.py <pr_root>")
        return 1
    path = os.path.join(os.path.abspath(sys.argv[1]), "skills", "weekly-digest", "SKILL.md")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL\n- cannot read SKILL.md: {e}")
        return 1
    lines = text.splitlines()
    errs = []
    i = next((k for k, l in enumerate(lines) if l.startswith("### Step 4, write and read back")), None)
    step4 = ""
    if i is None:
        errs.append("- SKILL.md has no '### Step 4, write and read back' heading")
    else:
        body = []
        for l in lines[i + 1:]:
            if re.match(r"^#{1,6} ", l):
                break
            body.append(l)
        step4 = "\n".join(body)
        if not any("render-profiles.py" in s.lower() and ("profiles page" in s.lower() or "competitors page" in s.lower())
                   and "claude project" in s.lower() for s in sentences(step4)):
            errs.append("- Step 4 has no sentence saying the profiles page is rebuilt with render-profiles.py and "
                        "published when the data is in the Claude project (holding 'render-profiles.py', "
                        "'profiles page' or 'Competitors page', and 'Claude project')")
    paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    parts = [("Step 4", step4)]
    for lead in ("**The read layer waits for the gate.**", "**First, bring the store up to date.**"):
        found = [p for p in paras if p.lstrip().startswith(lead)]
        if not found:
            errs.append(f"- SKILL.md has no paragraph opening with '{lead}'")
        parts += [(lead, p) for p in found]
    for name, p in parts:
        for s in sentences(p):
            t = NEVER.sub("", s)
            if SETUP.search(t) and SKIP.search(t):
                errs.append(f"- {name}: an exception for project-stored data: {s.strip()[:160]}")
    if errs:
        print("FAIL")
        print("\n".join(errs))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
