---
name: pull-from-figma
description: Sync a Figma frame (after the user's manual edits) back into the local HTML draft so the next AI iteration starts from what's actually in Figma. Use when the user says pull/bring back/sync from Figma, or wants to iterate further on a design they tweaked in Figma.
---

# /pull-from-figma

```
/pull-from-figma [project] [screen] <figma-frame-link>
```

1. **Cost check first.** Pulling is token-heavy. Ask (one line) how many changes are planned.
   If it's 1–3 small edits, suggest doing them directly in Figma or via a targeted
   `use_figma` edit instead of a full round trip.
2. **Cleanliness check.** Before pulling, check the frame for raw hex / unstyled text /
   detached instances. If found, suggest the user fixes them in Figma first (two clicks there,
   many tokens here) or run `/audit-design` — pulling a dirty frame bakes the mess in.
3. Load `figma:figma-design-to-code` before `get_design_context`. Pull the **frame** (node-id),
   never a whole page or file.
4. Rewrite `projects/[project]/screens/[screen]-[viewport].html` using the same conventions as
   `/generate-screen` (CSS vars named after variables, `.t-` text-style classes, `data-ds`
   components, `data-sizing`). Keep the previous version as `[screen]-[viewport].prev.html`.
5. Summarise what changed vs. the previous draft (3–5 bullets) — this is what the user changed
   by hand, useful to know.
6. If the user plans a long iteration in **Codex**, remind them to run `/export-skills` so
   Codex follows the same DS.
7. Append to `status.md`.
