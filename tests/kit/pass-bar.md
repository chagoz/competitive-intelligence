# Test kit pass bar

*What every run of the test kit must meet. `scripts/kit-check.py` reads this file and judges a set of runs against it. It was committed before the kit's first run, and only a reviewed pull request changes it. How the kit runs: `docs/checks.md`, Test kit.*

## Sheet sections

The candidate sheet sits between the lines `<!-- sheet -->` and `<!-- end sheet -->` in `gate-sheet.md`; the write plan comes after it and is not read here. Text the sheet must contain, each as written (`skills/weekly-digest/digest_check.py`, sheet mode, asks for the same). A candidate starts at a line such as `**A. claim**`; a folded line (`*Folded:*`) is not checked for the candidate parts.

- `Pick three signals to lead`: on the first line.
- `Event date:`: on every candidate.
- `Score:`: on every candidate.
- `Source:`: on every candidate.
- `Details:`: on the last line.

## Result fields

Keys every `result.json` must carry. `findings[].x` is a key on every finding. `findings`, `candidate_order`, `write_plan` and the row lists are lists; `in_window` and `on_sheet` are true or false; `event_date` is text.

- `findings`
- `candidate_order`
- `format`
- `low_quality_warning`
- `critical_rows`
- `good_practice_rows`
- `other_sheet_blocks`
- `write_plan`
- `judgment_calls`
- `findings[].id`
- `findings[].on_sheet`
- `findings[].letter`
- `findings[].status`
- `findings[].score`
- `findings[].threat`
- `findings[].grade`
- `findings[].certainty`
- `findings[].origin`
- `findings[].in_window`
- `findings[].event_date`
- `findings[].rule_used`

## Score ranges

Allowed values on a finding whose status is `scored`. A finding with another allowed status leaves score, threat and grade empty (null); it may keep a certainty, which belongs to its source and date. A run needs at least as many scored findings as the top picks. Sources: `rules/analysis-rules.md` (section 3 for score, threat and grade; section 2.2 for certainty) and `docs/data-contract.md` (Threat score, Talk/Implement).

- status: `scored`, `corporate event, not scored`, `out of window`, `not a signal`, `dropped`.
- score: a whole number from 1 to 5.
- threat: `🔴` or High, `🟡` or Moderate, `⚪` or Low.
- threat by score: High for 4 to 5, Moderate for 3, Low for 1 to 2.
- grade: Talk, Implement.
- certainty: `✅` or Confirmed, `🟠` or Reported, `◽` or Inferred.
- origin: `Self-declared`, `Independent, verified`.

## Picks

How far the top picks may differ across the runs of one set. The top picks are the first ids of `candidate_order`. Across all runs, the number of different ids among the top picks, minus `top`, may not exceed `max_extra_picks`. The top picks must be different ids of scored findings. On the frozen evidence, 30 earlier runs never differed in their top three (December 2026, before the sheet took its current title), so one swap is the allowance.

- top: 3
- max_extra_picks: 1
