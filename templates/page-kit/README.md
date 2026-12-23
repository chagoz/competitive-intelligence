# Page kit

The code behind every Claude page the system publishes: the digest, flash report, monthly review, profiles and stories pages. What each component is for, its rule and which blocks reuse it live in [`docs/design-system.md`](../../docs/design-system.md). This folder only holds the code.

| File | Holds |
|---|---|
| `kit.css` | Every style: colour tokens (light, and dark from the reader's system setting), then each component's rules |
| `fonts.css` | Hanken Grotesk, embedded so a page fetches nothing. Licence: `OFL.txt` |
| `icons.html` | One hidden SVG with a symbol per icon, drawn for this system |
| `kit.js` | Shared behaviour: the copy icon and its toast |
| `snippets.html` | The markup of every component, by id (F1, I1, L3...), with placeholders in [brackets] |
| `sheet.css` | Layout of a component review sheet only, never of a published page |

## Build a page

A page body is assembled from snippets only, then wrapped into one self-contained file:

```
python3 scripts/page-kit.py page body.html page.html --title "Competitive Intelligence Digest #20"
```

## Change a component

1. Find its id in `docs/design-system.md` and change its rule there first.
2. Change its markup in `snippets.html` and its styles in `kit.css`, at the end of that component's rules.
3. Run `python3 scripts/page-kit.py gallery gallery.html` and look at it at 390, 900 and 1400px wide, in light and dark.
4. Rebuild the pages that use it. Every page reads the same kit, so one change reaches all of them.
5. Raise `VERSION` and add the new number to `upgrades.py`: None when only styles or script changed, or a step that rewrites one old view to the new markup when a snippet changed. Operators' existing digest and Stories pages then follow the change at their next run (`scripts/refresh-page.py`).

A new block is checked against the reuse map in `docs/design-system.md` before anything new is drawn.
