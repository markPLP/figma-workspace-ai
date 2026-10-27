---
name: ds-finance-variables
description: Finance DS variables (colour surface/text/icon/border/status/chart, spacing, radius, effects). Use whenever generating or pushing any design that uses the Finance design system.
---

# Finance DS — Variables

Project-local design system written from the user's spec (dark navy, white text, green =
positive, red = negative). **Dark mode only.** There is no Figma library yet: these names are
the intended Figma variable paths (collection `Finance / Color`, `Finance / Space`,
`Finance / Radius`). In HTML drafts use them as CSS custom properties: `/` → `-`, e.g.
`surface/card` → `--surface-card`.

Contrast was checked against `surface/card` (#111D35). All text tokens pass WCAG AA (4.5:1).

## Hard rules
- Use only these values. Need something else → log `DS GAP:` in the project's `fix-list.md`.
- Green and red are **meaning, not decoration**: `positive` = money in, under budget, gains.
  `negative` = money out *when flagged*, over budget, losses. Never use them for brand accents
  or plain links.
- Don't show the sign by colour alone: always pair with `+` / `−`, an icon, or a label (A11Y).
- Ordinary expenses in a transaction list use `text/primary` with a `−` sign. Use
  `text/negative` only when something needs attention (over budget, a declined charge).

## Surface
| Variable | Value | Use for |
|---|---|---|
| `surface/page` | #0B1426 | App background behind everything |
| `surface/sunken` | #08101F | Sidebar, mobile tab bar, inset wells |
| `surface/card` | #111D35 | Cards, panels, list containers (the default content surface) |
| `surface/raised` | #18264A | Hover rows, inputs, chips, nested blocks inside a card |
| `surface/accent` | #34D399 | Primary button fill, selected tab indicator |
| `surface/positive-subtle` | #10302B | Background behind a positive badge or icon |
| `surface/negative-subtle` | #3A1B26 | Background behind a negative badge or icon, over-budget row |

## Text
| Variable | Value | Contrast on card | Use for |
|---|---|---|---|
| `text/primary` | #FFFFFF | 16.8 | Headings, amounts, body |
| `text/secondary` | #A9B4CC | 8.1 | Supporting text, meta, labels |
| `text/tertiary` | #8090B0 | 5.2 | Timestamps, placeholders, disabled hints |
| `text/positive` | #34D399 | 8.7 | Income, gains, under budget |
| `text/negative` | #F87171 | 6.1 | Over budget, losses, alerts |
| `text/on-accent` | #06231A | 8.7 on accent | Text and icons on `surface/accent` |

## Icon
Icons use the matching text value: `icon/primary` #FFFFFF, `icon/secondary` #A9B4CC,
`icon/positive` #34D399, `icon/negative` #F87171, `icon/on-accent` #06231A.

## Border
| Variable | Value | Use for |
|---|---|---|
| `border/subtle` | #1F2D4D | Dividers between rows, card outlines (decorative) |
| `border/default` | #2A3A5E | Chip and segmented-control outlines |
| `border/strong` | #5B6C94 | Input outlines (3.2:1 on card, meets the non-text 3:1 rule) |
| `border/focus` | #34D399 | Focus ring, 2px, offset 2px |

## Chart (budget categories, donut and bars)
`chart/1` #60A5FA (blue) · `chart/2` #A78BFA (violet) · `chart/3` #FBBF24 (amber) ·
`chart/4` #2DD4BF (teal) · `chart/5` #F472B6 (pink). Every chart colour is ≥6:1 on card.
Use them in this order. Never use green or red as a category colour, because those mean
positive and negative.

## Spacing (`space/*`)
`space/1` 4 · `space/2` 8 · `space/3` 12 · `space/4` 16 · `space/5` 20 · `space/6` 24 ·
`space/8` 32 · `space/10` 40 · `space/12` 48

Defaults: card padding `space/5` (mobile) / `space/6` (desktop). Gap between cards
`space/4` (mobile) / `space/6` (desktop). Page side gutter `space/4` (mobile) / `space/8`
(desktop). List row padding `space/3` vertical, `space/4` horizontal.

## Radius (`radius/*`)
`radius/sm` 8 (chips, inputs, small buttons) · `radius/md` 12 (buttons, icon tiles) ·
`radius/lg` 16 (cards) · `radius/full` 999 (avatars, progress bars, badges)

## Effects
`effect/card` — none. Cards are separated by surface colour and a `border/subtle` outline, not
shadows (shadows barely show on navy). `effect/overlay` — 0 16 40 rgba(0,0,0,0.45), only for
menus and modals.

## Pairings
- `surface/accent` + `text/on-accent` (primary button)
- `surface/positive-subtle` + `text/positive` (income badge or icon tile)
- `surface/negative-subtle` + `text/negative` (over-budget badge)
- `surface/card` + `text/primary` / `text/secondary` (default content)
