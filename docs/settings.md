# User settings

Every value an operator can set, its default, and where it lives.
Status: "locked" = decided, "open" = still being settled.

## Method behaviour

| Setting | Default | Lives in | Status |
|---|---|---|---|
| Recency window | 12 months | analysis-rules §2.1 | locked |
| Watch-list item window | first run uses the recency window; after, the run's cadence; an inline prompt window overrides | analysis-rules §2.1 | locked |
| Bets reading scope | Group 1, extendable to all groups | analysis-rules §2.8 | locked |
| "What's for us" line | off | configuration.md Settings, shape in the slack template; the short message's action intent needs it on | locked |
| Short message intent | question, asked under the first short message | configuration.md Settings, shapes in the slack template | locked |
| Monthly review window | calendar: the previous calendar month. Rolling: the 30 days that end the day before the research pass | configuration.md Settings, used by operating-rules §8 | locked |
| Lost-deal pull | on when a source is configured | operating-rules §8 + configuration.md | open (source types) |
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

## Workspace wiring

| Setting | Lives in |
|---|---|
| Notion page and database titles | configuration.md |
| Slack channel | configuration.md |
| CRM / lost-deal fields | configuration.md |
| Cadence and scheduled tasks | configuration.md |
| External sources | configuration.md |
