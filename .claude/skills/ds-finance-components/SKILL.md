---
name: ds-finance-components
description: Finance DS components (buttons, inputs, chips, navigation, cards, transaction rows, progress bars, amounts) with variants and rules. Use whenever generating or pushing any design that uses the Finance design system.
---

# Finance DS — Components

There's no Figma library yet. These are the intended component sets, and the names are what
the Figma components should be called when built. In HTML drafts mark each one with
`data-ds="[Name]"` and `data-variant="Prop=Value, …"`.

**Always use the component. Never override its radius, padding or colour to match a
reference.** Missing pattern → `DS GAP:` in `fix-list.md`, don't fake it.

All values come from `ds-finance-variables` and `ds-finance-type`.

## Form elements
| Component | Variants | Spec |
|---|---|---|
| `Button` | Type=Primary / Secondary / Ghost · Size=Md / Sm · Icon=None / Leading / Only | Md: height 40, padding 0 `space/4`, `radius/md`, `Label/Default`. Sm: height 32, padding 0 `space/3`, `radius/sm`, `Label/Small`. Primary = `surface/accent` + `text/on-accent`. Secondary = `surface/raised` + `text/primary` + `border/default`. Ghost = transparent + `text/secondary`. |
| `Search Input` | State=Default / Focus | Height 40, `surface/raised`, 1px `border/strong`, `radius/sm`, padding 0 `space/3`, gap `space/2`, search icon `icon/secondary`, `Body/Default`, placeholder `text/tertiary`. Focus: `border/focus`. |
| `Chip` | Selected=False / True | Height 32, padding 0 `space/3`, `radius/full`, `Label/Small`. False: transparent + 1px `border/default` + `text/secondary`. True: `surface/raised` + `text/primary` + 1px `border/strong`. |
| `Segmented Control` | Items=2 / 3 / 4 | Container `surface/sunken`, padding `space/1`, `radius/sm`. Each item height 32, `Label/Small`; selected item `surface/raised` + `text/primary`, others `text/secondary`. Used for period switches (Week / Month / Year). |

## Navigation
| Component | Variants | Spec |
|---|---|---|
| `Sidebar` | — | Desktop only. Width 240, `surface/sunken`, padding `space/6` `space/4`, gap `space/8`. Logo on top, then `Nav Item` list, then the user block at the bottom. |
| `Nav Item` | State=Default / Active · Viewport=Desktop / Mobile | Desktop: height 40, padding 0 `space/3`, gap `space/3`, `radius/sm`, icon 20 + `Label/Default`. Active: `surface/raised` + `text/primary`, icon `icon/positive`. Default: `text/secondary`. Mobile: column, icon 24 + `Label/Small`, active `text/positive`. |
| `Tab Bar` | — | Mobile only. Height 72 (includes 16 bottom safe area), `surface/sunken`, top 1px `border/subtle`, 4 `Nav Item` Viewport=Mobile spread evenly. |
| `Top Bar` | Viewport=Desktop / Mobile | Desktop: page title `Heading/H1` + right-side actions, padding `space/8` horizontal. Mobile: height 56, padding 0 `space/4`, title `Heading/H2` + one icon button. |

## Data display
| Component | Variants | Spec |
|---|---|---|
| `Card` | Padding=Default / None | `surface/card`, 1px `border/subtle`, `radius/lg`, padding `space/6` desktop / `space/5` mobile, gap `space/4`. Header row: title `Heading/H2` + optional action (`Button` Ghost Sm). |
| `Stat Card` | Trend=Up / Down / None | A `Card` with: label `Body/Small` `text/secondary`, amount `Heading/H2` `text/primary`, and a trend line (`Trend Badge` + `Body/Small` `text/tertiary` "vs last month"). |
| `Trend Badge` | Direction=Up / Down · Meaning=Positive / Negative | Height 24, padding 0 `space/2`, `radius/full`, arrow icon 12 + `Label/Small`. Positive: `surface/positive-subtle` + `text/positive`. Negative: `surface/negative-subtle` + `text/negative`. Direction and meaning are separate: spending going **down** is Positive. |
| `Amount` | Sign=Income / Expense · Emphasis=Default / Alert | Always `Label/Default` (rows) with tabular figures. Income: `+$1,240.00` in `text/positive`. Expense: `−$84.20` in `text/primary` (Default) or `text/negative` (Alert). Use the real minus sign "−". |
| `Category Icon` | Category=Groceries / Dining / Transport / Housing / Shopping / Entertainment / Health / Income / Bills | 40×40, `radius/md`, `surface/raised`, 20px icon in `icon/primary`. Income uses `surface/positive-subtle` + `icon/positive`. |
| `Transaction Row` | State=Default / Hover · Viewport=Desktop / Mobile | Row, padding `space/3` `space/4`, gap `space/3`, bottom 1px `border/subtle`. `Category Icon` + text column (merchant `Body/Default` `text/primary`, meta `Body/Small` `text/tertiary`) filling, then `Amount`. Desktop adds category, account and date columns. Hover: `surface/raised`. |
| `Progress Bar` | Status=On Track / Near Limit / Over | Height 8, `radius/full`, track `surface/raised`. Fill: On Track = the category's `chart/*` colour. Near Limit (≥85%) = `chart/3`. Over (>100%) = `text/negative` value, full width. |
| `Budget Row` | Status=On Track / Near Limit / Over | Column, gap `space/2`. Top row: `Category Icon` (32 at mobile) + name `Body/Default` + spent/limit `Label/Default` (e.g. `$412 / $500`). Then `Progress Bar`. Then `Body/Small` remaining ("$88 left" `text/secondary`, or "$36 over" `text/negative`). |
| `Avatar` | Size=32 / 40 | `radius/full`, `surface/raised`, initials `Label/Small` `text/primary`. |
| `Donut Chart` | — | Ring with 16px stroke, segments in `chart/1…5` order, centre: total `Heading/H2` + label `Body/Small` `text/secondary`. Legend rows below or beside. |
| `Line Chart` | — | 2px line in `text/positive` value for balance, area fill the same at 12% opacity, gridlines `border/subtle`, axis labels `Body/Small` `text/tertiary`. |

## Decision rules
- **Trend Badge vs Amount colour:** a badge shows the change. An amount's colour shows money
  direction (income vs expense).
- **Chip vs Segmented Control:** chips filter a list and several can be selected. A segmented
  control switches one view (period).
- **Mobile vs desktop navigation:** mobile uses `Tab Bar` (Home, Transactions, Budget, Profile),
  desktop uses `Sidebar`. Never both.
