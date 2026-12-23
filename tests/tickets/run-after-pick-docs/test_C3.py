"""C3: every doc line about the run matches the skills: Slack asks where to
post, where the update notice appears, where the short message is chosen,
the glossary Fork entry.

What the skills do (2.24.0), and the doc lines that said otherwise:
 a. Posting. The run never posts or sends the short message: it hands you
    the chosen post in a code block, ready to paste (weekly-digest Phase 2
    Step 6, "Do not auto-post"; operating-rules.md §11). It asks once which
    tool your team reads (the ping question), never where to post for you.
    Said otherwise: docs/faq.md, Something broke, "Slack post doesn't send |
    ... check it's asking you where to post"; docs/setup-guide.md Step 4,
    "it asks where to post rather than posting automatically";
    docs/using-the-system.md, "engagement tracking reads Slack" (no run
    reads reactions until posting is automated).
 b. Update notice. On the weekly digest the update line is the first row
    of the improvements message, after the digest (operating-rules.md §12).
    The setup guide says so on 2.24.0: kept as a guard.
 c. Short message intent. On the weekly digest it is asked as a row of the
    improvements message, after the result (weekly-digest Phase 2 Step 2
    and Phase 3; slack-message-template.md, Asking the intent), never under
    the first short message. Said otherwise: docs/glossary.md, docs/
    settings.md, docs/using-the-system.md and your-workspace/
    configuration.md ("under your first / the first / your next short
    message").
 d. Fork. The fork holds the method the plugin installs from; your company
    lives in the data folder in your Claude project, never in the fork
    (setup writes it there). Said otherwise: docs/glossary.md, Fork, "which
    you then fill with your company".

Asserts:
 a1. no doc sentence says the system asks (you) where to post;
 a2. docs/faq.md keeps a table row on a post that does not send (or go
     out), and every such row says you paste, copy or post it yourself
     (also: drop it into, put it in, share it in, ready for you to ...;
     "never sends it automatically" alone is not enough: it implies a send
     after you say where);
 a3. a docs/setup-guide.md Step 4 unit on the Slack or post options says
     the same;
 a4. no doc sentence says engagement or reactions are read or tracked
     from Slack, unless it says that waits (until, wait, not yet, by hand,
     manual, never, no run);
 b1. a doc unit says the weekly digest's update line comes after the
     digest, in the improvements message (the unit names an update, the
     digest, the improvements message, and "after" or "first row");
 c1. no sentence in the docs or in your-workspace/configuration.md says
     the intent is asked under, below, beneath or with your (or the)
     first or next short message (or post);
 c2. a doc unit naming the intent says it is chosen in the improvements
     message (or "ways to sharpen", or after the digest or the result);
 d1. docs/glossary.md has a Fork row that does not say you fill the fork
     with your company ("which you (then) fill", "you fill it with", "fill
     it / the fork / your copy", "the fork is filled"; a "fill" whose
     object is the data folder is fine), and that says what the fork is for (the plugin,
     install, updates, sync, marketplace) or where your data lives
     instead (data folder, project).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CONFIG = "your-workspace/configuration.md"

ASK_WHERE = re.compile(r"\bask\w*\b[^.|]{0,40}\bwhere to post\b", re.I)
PASTE = re.compile(r"\bpaste\w*|\bcop(y|ies)\b|\byourself\b|\bby hand\b|\byou (can )?(post|share|send)\b"
                   r"|\bdrop\w* (it |them )?into\b|\bput (it|them) in\b|\bshare (it|them) in\b"
                   r"|\bready for you to\b", re.I)
NOT_SENT = re.compile(r"\b(send|sent|sends|go(es)? out|posted|post)\b", re.I)
ENGAGE = re.compile(r"\b(engagement|reactions|replies)\b", re.I)
READS_SLACK = re.compile(r"\b(reads?|reading|tracks?|tracking|logs?|counts?)\s+(\w+\s+){0,2}slack\b|\bfrom slack\b", re.I)
WAITS = re.compile(r"\bwait\w*|\buntil\b|\bnot yet\b|\bby hand\b|\bmanual\w*|\bnever\b|\bno run\b", re.I)
UPDATE = re.compile(r"\bupdate\b|\bnew version\b", re.I)
WEEKLY = re.compile(r"\bweekly digest\b|\bdigest\b", re.I)
IMPROVE = re.compile(r"improvements? message|ways to sharpen|improvement matrix", re.I)
AFTER_FIRST = re.compile(r"\bafter\b|\bfirst row\b", re.I)
UNDER_FIRST = re.compile(r"\b(under|below|beneath|with) (your|the) (first|next) (short message|post)\b", re.I)
INTENT = re.compile(r"\bintent\b|how your team post ends", re.I)
AFTER = re.compile(r"improvements? message|ways to sharpen|improvement matrix"
                   r"|after (the|your) (digest|result|edition)", re.I)
# "fill" only when its object is the fork: "Setup fills your data folder in
# your Claude project, not the fork" is a correct fix.
FILL = re.compile(r"\b(which|that) you (then )?fill\b|\byou (then )?fill (it )?with\b"
                  r"|\bfill\w*\s+(it|this|that|(the|your|this|that) (fork|copy))\b"
                  r"|\b(fork|copy|it) (is|gets) filled\b", re.I)
FORK_FOR = re.compile(r"\bplugin\b|\binstall\w*|\bupdate\w*|\bsync\w*|\bmarketplace\b|data folder|\bproject\b", re.I)


def run():
    problems = []
    docs = h.docs()
    by = dict(docs)

    # a1, a4, c1 over every doc sentence (c1 also over the configuration template)
    config = h.read(CONFIG, required=False)
    for rel, text in docs + ([(CONFIG, config)] if config else []):
        for _, t in h.text_units(text):
            for s in h.sentences(t):
                low = s.lower()
                if rel != CONFIG:
                    for m in ASK_WHERE.finditer(low):
                        if not h.negated(low, m.start()):
                            problems.append(f"a1 {rel}: says the system asks where to post; it never posts, it "
                                            f"hands you the post to paste: {s[:200]}")
                    if ENGAGE.search(s) and READS_SLACK.search(s) and not WAITS.search(s):
                        problems.append(f"a4 {rel}: says engagement is read from Slack; no run reads it until "
                                        f"posting is automated: {s[:200]}")
                if UNDER_FIRST.search(s):
                    problems.append(f"c1 {rel}: says the short message intent is asked under the first or next "
                                    f"short message; the weekly digest asks it in the improvements message, "
                                    f"after the result: {s[:200]}")

    # a2: the FAQ row on a post that does not send
    faq = by.get("docs/faq.md")
    if faq is None:
        problems.append("a2 docs/faq.md: missing")
    else:
        rows_found = 0
        for _, t in h.text_units(faq):
            if not t.startswith("|"):
                continue
            c = h.cells(t)
            if len(c) < 2 or not re.search(r"\b(post|short message|slack)\b", c[0], re.I):
                continue
            if not NOT_SENT.search(c[0]) or re.fullmatch(r"[-: ]*", c[0]):
                continue
            rows_found += 1
            fix = " ".join(c[1:])
            if not PASTE.search(fix):
                problems.append(f"a2 docs/faq.md: the row on a post that does not send does not say you paste "
                                f"or post it yourself: {t[:220]}")
        if not rows_found:
            problems.append("a2 docs/faq.md: no table row on a post that does not send; keep it and say you "
                            "paste or post it yourself")

    # a3: setup guide Step 4 on the Slack or post options
    guide = by.get("docs/setup-guide.md")
    if guide is None:
        problems.append("a3 docs/setup-guide.md: missing")
    else:
        for head, t in h.text_units(guide):
            if not re.match(r"step 4\b", head, re.I):
                continue
            if not re.search(r"\bslack\b|post options?\b", t, re.I):
                continue
            if not PASTE.search(t):
                problems.append(f"a3 docs/setup-guide.md, Step 4: the Slack or post check does not say you "
                                f"paste or post it yourself: {t[:220]}")

    # b1: the weekly digest's update line, after the digest
    if not any(UPDATE.search(t) and WEEKLY.search(t) and IMPROVE.search(t) and AFTER_FIRST.search(t)
               for _, text in docs for _, t in h.text_units(text)):
        problems.append("b1: no doc says the weekly digest's update line comes after the digest, in the "
                        "improvements message")

    # c2: where the intent is chosen
    if not any(INTENT.search(t) and AFTER.search(t) for _, text in docs for _, t in h.text_units(text)):
        problems.append("c2: no doc says the short message intent is chosen in the improvements message, "
                        "after the digest")

    # d1: the glossary Fork entry
    glossary = by.get("docs/glossary.md")
    rows = [h.cells(t) for _, t in h.text_units(glossary or "") if t.startswith("|")]
    fork = [c for c in rows if c and c[0].strip().lower() == "fork" and len(c) > 1]
    if not fork:
        problems.append("d1 docs/glossary.md: no Fork entry")
    for c in fork:
        meaning = " ".join(c[1:])
        if FILL.search(meaning):
            problems.append(f"d1 docs/glossary.md: the Fork entry says you fill the fork with your company; "
                            f"your company lives in the data folder in your project: {meaning[:200]}")
        if not FORK_FOR.search(meaning):
            problems.append(f"d1 docs/glossary.md: the Fork entry says neither what the fork is for (the "
                            f"plugin, updates) nor where your data lives instead: {meaning[:200]}")
    return problems


if __name__ == "__main__":
    h.finish(run)
