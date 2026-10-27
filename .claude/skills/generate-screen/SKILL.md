---
name: generate-screen
description: Build a LOCAL HTML draft of a screen using the project's design-system skills, brief and references — no Figma push. The draft surface for reviewing a design before spending tokens on Figma. Use when the user asks to design/generate/build/mock up a screen, page, widget, modal or dashboard for a project.
---

# /generate-screen

```
/generate-screen [project] [screen] [--viewport=mobile|desktop|both] [--mode=light|dark]
```

## Load (all of it, explicitly)
1. `projects/[project]/brief.md`, `status.md`, `refs/refs.md`, `fix-list.md`.
2. The design system named in the brief → **read** `ds-[slug]-variables`, `ds-[slug]-type`,
   `ds-[slug]-components` (SKILL.md + the group files you'll need). Name them to yourself;
   the type skill is the one most often skipped. If they don't exist → stop, suggest
   `/train-design-system`. If the project has no design at all (no DS, no pinned visual
   direction), use the `frontend-design` skill first to agree a design plan, then save it as
   `ds-[slug]-*` skills. Never use it when a DS or brief already sets the look.
3. Look at the reference images themselves, not just refs.md.

## Build
Write `projects/[project]/screens/[screen]-[viewport].html` — one self-contained file:

- **Tokens as CSS custom properties named after the Figma variables** —
  `--surface-default`, `--text-subtle`… with light/dark blocks. This keeps the name mapping
  for the push step. Use only tokens from the skill.
- **Text classes named after text styles** — `.t-h2`, `.t-body-md` — values from the type skill.
  No font size that isn't a style.
- **Components marked with data attributes** so the push step knows what to instance:
  `<button data-ds="Button" data-variant="Type=Primary, Size=Md">`. Don't restyle a component
  to match a reference (e.g. pill-shaped when the DS radius is 8).
- **Flexbox layout mirroring auto layout** — every container is a row or column with gap +
  padding. No absolute positioning, no CSS grid tricks that can't become auto layout.
  Mark sizing intent: `data-sizing="fill|hug|fixed"` on major containers.
- Viewport frame widths: mobile 390, desktop 1440 (unless brief says otherwise).
- Realistic content (real-looking names, numbers, copy) — not lorem ipsum.
- Images: neutral placeholder blocks with a label; no hotlinked stock photos.

## After
1. Tell the user the file path to open in their browser.
2. List, in ≤5 bullets: which ds components were used, any `DS GAP` (added to `fix-list.md`),
   and anything you were unsure about.
3. **Small issues go in `fix-list.md`**, not into immediate rework. Encourage drafting the
   remaining screens first, then fixing in one batch.
4. Next step: `/push-to-figma [project] [screen] <link>` when the user is happy.
5. Append a line to `status.md`.
