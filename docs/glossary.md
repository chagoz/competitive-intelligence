# Glossary

*Every word the system uses, in plain words, grouped by where you meet it. Setup and the outputs use these words; the rules files define them in full.*

## Roles

| Word | What it means here |
|---|---|
| Editor in chief | Your role as the operator: you select and validate what the system brings you |
| Operator | The person who runs the system, often in product or marketing |

## Your inputs

| Word | What it means here |
|---|---|
| About us | Your file on who you are: what you are and what you are not, what buyers choose you for, where a competitor could hurt you, who buys, where you lose. It is the lens every signal is judged through |
| Competitor | Every company your buyers weigh against you, by your own evidence. Not only direct rivals: competitors fall into five groups |
| Group | How close a competitor is to your business, from 1 · Direct to 5 · Alternatives buyers already use |
| Pace | How often a topic should move: weekly, monthly or quarterly. On screen: how often it moves |
| Theme watch | A place where a competitor could hurt you: a dimension where a competitor getting better would cost you deals. On screen: where a competitor could cost you deals. Not the same as a topic you follow |
| To sort | Where a competitor waits until you place it in its group, after your first edition |
| Topic | A subject you follow in your watch list, such as a regulation or AI in your field. On screen: topics to follow |
| Topic log | The file where each weekly digest notes what each topic found, and where it came from. A topic that finds nothing, finds only noise, stays quieter than its pace, or never gets picked comes back to you |
| Voice | How your company sounds, read from your own material and kept in voice.md. Without it, the system writes in a neutral voice |
| Watch list | Your file of the topics you follow, with what to look for and what to leave out in each |

## The weekly run

| Word | What it means here |
|---|---|
| Research pass | The first half of a run: the system researches and scores, then stops at the gate |
| Candidate sheet | The list of signals the system brings you before the gate, more than there are slots |
| Gate | The moment the system stops and waits for you. You pick the signals that lead the edition. No edition and no message goes out before that |
| Write pass | The second half of a run, after your pick: the system drafts the message options, then writes the edition |
| Sufficiency | The system's check of its own search before every edition: it looked in the right places, it found enough to choose from, and it can rank what it found against what matters to you |
| Eventfulness bar | The line a change must clear before an adjacent, partner or emerging competitor (groups 2 to 4) is reported. Restated claims and cosmetic rebrands never clear it. You can set it in configuration.md |
| New on your radar | A suggestion, after the digest, that shows at most three companies a run found while reading, each tied to your topics, to a place where a competitor could hurt you, or to your buyers. None joins your list unless you say so |
| Evidence registry | The sources the system checks for each competitor, how often, and when each was last checked. On screen: sources we check |

## Scores and source tags

| Word | What it means here |
|---|---|
| Signal | Something a competitor or your market did, found by the system, with its date and its source |
| Talk and Implement | The first mark on a signal: is it real yet? 🗣️ Talk means announced or claimed, with nothing verified as shipped. 🔧 Implement means verified as shipped, or in effect for a company event such as a closed deal or a person already in the role |
| Our reading | Our conclusion from public sources put side by side, never a statement the company confirmed. A reality check verdict is our reading: Talk or Implement, then one short clause of what it means for you |
| Item | One point on a profile: a short title, one or two sentences, then its parts (the day it was read, Talk or Implement, threat, story, sources) |
| Story | Several signals from one competitor towards one thing, over weeks or months, such as a problem it writes about, then a webinar, then a feature. Shown from its third step. Other competitors can join the same story |
| Story list | The folder stories/ inside your data folder: one file per visible story, across every competitor. The Stories page shows it |
| Event | A moment a competitor stages to show or explain something: a webinar, a summit, a demo day, a launch event. A kind of signal, graded Talk or Implement |
| High, Moderate, Low | The second mark on a signal: how much it could hurt you. 🔴 High is 4 to 5, 🟡 Moderate is 3, ⚪ Low is 1 to 2 |
| Self-declared and Independent, verified | The source tags: who is speaking. Self-declared is the company's own words, such as its site, its press release or its post. Independent, verified is a third party with no reason to favour the company |
| Corporate event | Funding, an acquisition, a partnership, a senior hire. Recorded with its date and Talk or Implement, never scored on threat |
| Scored truth | The shared picture every department reads: each signal with its two marks, so everyone reads the same facts with the same weight |

## What you receive

| Word | What it means here |
|---|---|
| Competitor profile | The full record of one competitor: its positioning, its signals and its sources. Every run enriches it |
| Edition | One issue of an output: a weekly digest, a monthly review or a flash report |
| Flash report | An edition that replaces the weekly digest when a week's research converges on one question with a live business consequence, researched in depth |
| Mission | One specific question answered on demand, such as research for a customer request. Never scheduled |
| Monthly review | The monthly edition. The monthly-reality-check skill writes it, after checking every competitor's claims against what users and support pages show |
| Short message | The hook you post where your team talks, also called the short version, with three signals in one line each and a link to the edition. It comes right after the digest's link, ready to paste. The system drafts up to three options, each from a different angle: what happened, the trend, what buyers will hear |
| Angle | How the three bullets of a short message tell the week: what happened, the trend, or what buyers will hear. Each of the three options takes one angle |
| Short message intent | What the one 💬 line after the short message's bullets does: none, who it touches, question or action. You set it in configuration.md, and the system asks it among the suggestions to improve your inputs after your first digest |
| Weekly digest | The weekly edition: the three signals you picked, then the topics, the follow-up tracker, the competitor pulse, opportunities and next week's watch list |
| What's for us callout | The short box under each high-threat lead signal in the digest: what the signal means for us, with the OKR it touches. Always there; no setting turns it off |
| What's for us line | An optional line in the digest, marked 🌟, that names one action and the team it suits. Off by default in configuration.md; the setting covers this line only, never the callouts. The short message's action intent reuses it |

## Where things live

| Word | What it means here |
|---|---|
| Archive | The folder archive/ inside your data folder. Once a month, after your yes, history older than the archive window (six months by default) moves there. Nothing is deleted, and weekly digests never read it |
| Data folder | The folder competitive-intelligence/ in your Claude project. It holds your files, your profiles and your past editions. It is the source of truth |
| Fork | Your own copy of this repository on GitHub, which the plugin installs and updates from. Your company's data lives in your Claude project |
| Read layer | The place where an edition is published as a document for your readers, such as a Claude Doc, Notion or a Claude Artifact |
| Run log | One small file per run in runs/, in your data folder: what the run read, changed and could not open. Shown only when you ask |
| Your answers | A section of configuration.md: one dated line per answer that changes nothing else, so you are never asked twice |
