---
name: audit-design
description: Audit a Figma frame or page against the design system — fills/strokes without bound variables, text without styles, off-scale sizes, detached or lookalike components, wrong variable for the context, missing auto layout, contrast issues — then offer fixes. Use when the user asks to audit, check, review or lint a Figma design for design-system compliance.
---

# /audit-design

```
/audit-design <figma-frame-or-page-link> [--fix] [--project=slug]
```

## Setup
Load `figma:figma-use`. Identify the design system (from `--project` brief, or ask) and read
its three `ds-*` skills.

## Checks (run via `use_figma`, read-only unless --fix)
| Check | Violation |
|---|---|
| Fills / strokes | Solid paint with no bound variable (raw hex) |
| Wrong token | Bound, but to a variable meant for another context (e.g. `text/*` used as a surface fill, `border/error` on a non-error field) — judge against the variables skill's "when to use" |
| Text | Text node with no text style; style exists but local overrides on size/weight |
| Type scale | Font size/weight not present in the type skill |
| Components | Detached instances; groups/frames that look like a DS component (same shape + label) but aren't instances; instance overrides that break the component (radius, padding, fill) |
| Layout | Frames with 2+ children and no auto layout; children Fixed where Fill was clearly intended |
| Spacing / radius | Raw numbers where spacing/radius variables exist |
| Effects | Shadows not using an effect style |
| Contrast | Text/background pairs below WCAG AA (4.5:1 body, 3:1 large/UI) |

## Output
Write `projects/[slug]/audit-[screen]-[YYYY-MM-DD].md` (or report inline when no project):
summary counts per check, then a table `node name | node id | issue | suggested fix`.
Group by severity: **breaks DS** (raw values, detached) → **wrong choice** (wrong token,
contrast) → **polish** (layout sizing).

## --fix
Apply only unambiguous fixes (raw hex that exactly matches one variable value → bind it;
unstyled text that exactly matches one style → apply it; detached instance → swap back).
For ambiguous ones, list options and ask. Never change layout without asking.
Report what was fixed, and add remaining items to the project's `fix-list.md`.
