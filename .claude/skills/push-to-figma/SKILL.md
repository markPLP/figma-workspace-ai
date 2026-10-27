---
name: push-to-figma
description: Turn a local screen draft into a real Figma frame that uses the design system properly — auto layout, bound variables, text styles, component instances. Use when the user says push/send/build this in Figma, or gives a Figma link after approving a local draft.
---

# /push-to-figma

```
/push-to-figma [project] [screen] <figma-file-or-page-link> [--viewport=mobile|desktop|both]
```

## Prerequisites (mandatory)
1. Load `figma:figma-use` **and** `figma:figma-generate-design` before any `use_figma` call.
2. Read `ds-[slug]-variables`, `ds-[slug]-type`, `ds-[slug]-components` again — explicitly.
3. Read `projects/[project]/screens/[screen]-[viewport].html` and `fix-list.md` (apply any
   open fixes for this screen during the push — cheaper than a later round trip).
4. No link given → use "Figma file (output)" from `brief.md`. Still none → ask.

## Build rules
- Target a **Working** page, never a Final page. New frame named
  `[Screen] — [Viewport] — v[N]`; if that name exists, increment N. Never overwrite a frame
  without asking.
- Import DS assets from the library: component sets by key/name, variables by exact name, text
  styles by name, effect styles by name.
- Map the draft: CSS `--token` → bound variable; `.t-style` → text style;
  `data-ds` / `data-variant` → component **instance** with those variant props set;
  flex row/column → auto layout (direction, gap, padding); `data-sizing` → Fill / Hug / Fixed.
- **Never** hardcode hex, font sizes, or build a component lookalike from raw shapes. If a
  variable/style/component can't be found, leave a clearly named placeholder and log it.
- Build **section by section** (header, then each section), verifying each before the next.
  Don't attempt the whole screen in one call.
- Set explicit modes (light/dark) on the frame per brief.

## Verify (once)
Take **one** screenshot of the finished frame and run a quick self-check via `use_figma`:
count of fills without a bound variable, text nodes without a style, non-instance nodes that
look like DS components. Report the counts; if non-zero, list them in `fix-list.md` as
`DS VIOLATION:` rather than looping on fixes.

## Report
- Frame link (with node-id).
- What applied cleanly; what didn't (e.g. "shadow not applied — not in any skill"). If a miss
  came from a gap in a ds-* skill, offer to add it to that skill so it doesn't recur.
- Remind the user: polish spacing/alignment **by hand in Figma**, clean up any violations,
  then `/audit-design`.
- Append frame link + summary to `status.md`.
