---
name: ds-finance-type
description: Finance DS type styles (font, sizes, line heights, weights, desktop and mobile values). Use whenever generating or pushing any design that uses the Finance design system.
---

# Finance DS — Type

Font: **Inter** (Google Fonts), weights 400 / 500 / 600 only. Every amount uses **tabular
figures** (`font-variant-numeric: tabular-nums`; in Figma, OpenType → Tabular figures) so
columns of numbers line up.

**Never use a size or weight that isn't in this list.** Pick the nearest style.

In HTML drafts the class is `t-` plus the style name in kebab-case, e.g. `Heading/H2` →
`.t-heading-h2`. Mobile values apply at the 390 frame.

| Figma style | Desktop size / line / weight | Mobile size / line / weight | Letter spacing | Typical use |
|---|---|---|---|---|
| `Display/Amount` | 40 / 48 / 600 | 32 / 40 / 600 | −0.02em | Total balance, the one hero number per screen |
| `Heading/H1` | 28 / 36 / 600 | 24 / 32 / 600 | −0.01em | Page title |
| `Heading/H2` | 20 / 28 / 600 | 18 / 26 / 600 | −0.01em | Card and section titles, stat-card amounts |
| `Heading/H3` | 16 / 24 / 600 | 16 / 24 / 600 | 0 | Sub-section titles, list group headers |
| `Body/Large` | 16 / 24 / 400 | 16 / 24 / 400 | 0 | Intro text, empty states |
| `Body/Default` | 14 / 20 / 400 | 14 / 20 / 400 | 0 | Most text, row titles |
| `Body/Small` | 12 / 16 / 400 | 12 / 16 / 400 | 0 | Meta, timestamps, chart axis labels |
| `Label/Default` | 14 / 20 / 500 | 14 / 20 / 500 | 0 | Buttons, tabs, amounts in rows |
| `Label/Small` | 12 / 16 / 500 | 12 / 16 / 500 | 0.02em | Badges, chips, overlines |

Usage is guidance, not a rule. The hard rule is: only these styles.
