---
name: handoff-docs
description: Generate developer/designer handoff documentation for finished Figma frames — screen purpose, component usage and variants, tokens, spacing, states, responsive behaviour and accessibility notes. Use when the user says handoff, dev handoff, spec, documentation, or the design is ready for a developer.
---

# /handoff-docs

```
/handoff-docs <figma-frame-link> [--project=slug]
```

1. Load `figma:figma-use` (and `figma:figma-design-to-code` before any `get_design_context`).
   Read the project's brief and ds-* skills.
2. Suggest running `/audit-design` first if it hasn't been run on this frame (check
   `status.md`). Handing off a frame with raw values hands off the mess.
3. For each frame, document:
   - **Purpose** — one line from the brief.
   - **Structure** — sections top to bottom, each with its auto-layout direction/gap/padding
     expressed as **token names**, not px only.
   - **Components** — instance → component + variant props; any intentional overrides.
   - **Tokens used** — variables and text styles (names), grouped.
   - **States** — hover, focus, disabled, empty, loading, error. If a needed state isn't
     designed, list it under **Missing states** rather than inventing it.
   - **Responsive** — what changes between mobile and desktop frames.
   - **Accessibility** — contrast of key pairs (computed), focus order, touch targets ≥ 44px,
     labels for icon-only buttons, heading levels. Mark anything you're inferring.
   - **Open questions** for the developer/designer.
4. Write to `projects/[slug]/handoff-[screen].md`. Offer to publish it as a shareable page if
   it's going to someone else.
5. Remind the user to review it — AI doesn't know the team's usability rules unless they're
   written down.
