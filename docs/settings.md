# User settings

Every value an operator can set, its default, and where it lives.
Status: "locked" = decided, "open" = still being settled.

## Method behaviour

| Setting | Default | Lives in | Status |
|---|---|---|---|
| Recency window | 12 months | analysis-rules §2.1 | locked |
| Watch-list item window | first run uses the recency window; after, the run's cadence; an inline prompt window overrides | analysis-rules §2.1 | locked |
| Bets reading scope | Group 1, extendable to all groups | analysis-rules §2.8 | locked |
| "What's for us" line (🌟, not the callouts) | off | configuration.md Settings, shape in the slack template; the short message's action intent needs it on | locked |
| Short message intent | question, chosen in the improvements message after the first digest | configuration.md Settings, shapes in the slack template | locked |
| Monthly review window | calendar: the previous calendar month. Rolling: the 30 days that end the day before the research pass | configuration.md Settings, used by operating-rules §8 | locked |
| Absorbed competitors | not yet chosen, asked at the first bought company: merge into the buyer (Follow [buyer] instead), or keep both, linked (Follow both as one company) | configuration.md Settings, used by analysis-rules §2.2.3 | locked |
| Quiet digests before a proposal | 2: the second quiet weekly digest in a row proposes a slower rhythm or a wider watch. Can be 1 | configuration.md Settings, used by operating-rules §10.2 | locked |
| Lost-deal pull | on when a source is configured | operating-rules §8 + configuration.md | open (source types) |
| Archive window | 6 months: older history moves to `archive/` in the monthly review's write pass, on the operator's yes | configuration.md Settings, used by docs/data-contract.md Archive | locked |
| Nearby product areas that count for direct | none: only the category in about-us.md counts | configuration.md Settings, used by analysis-rules §1.3 | locked |
| Role word | "operator" (convention, not per-operator) | all skills | locked |

## Operator content

| Setting | Lives in |
|---|---|
| Category / product-area definition | about-us.md |
| Watch-list themes (3 to 5) | watch-list.md |
| Reader groups / teams | about-us.md |
| Loss patterns | about-us.md |
| Competitor list and group placement | competitor-list.md |
| Names you answered "not a competitor" | competitor-list.md, Not competitors |
| Answers that change nothing else (keep as is, keep after a quiet market) | configuration.md, Your answers |

## Workspace wiring

| Setting | Lives in |
|---|---|
| Notion page and database titles | configuration.md |
| Slack channel | configuration.md |
| CRM / lost-deal fields | configuration.md |
| Cadence and scheduled tasks | configuration.md |
| External sources | configuration.md |
