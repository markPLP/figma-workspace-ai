---
name: new-project
description: Scaffold a new design project in projects/[slug]/ from the template (brief, status log, fix list, refs, screens) and help the user fill in a specific brief. Use when the user starts designing something new — "new project", "start a design for…", "I want to design an app that…".
---

# /new-project

```
/new-project [slug]
```

1. Copy `projects/_template/` → `projects/[slug]/` (refuse if it already exists — offer to open it).
2. Interview the user to fill `brief.md` — **one short round of questions**, offering "decide
   for me" on each: product type, primary user, their main job, viewports, light/dark, which
   design system (list `design-systems/*/` that have ds-* skills), Figma output file link,
   screens needed.
3. Push for **specificity** on each screen's content — "which 4 metrics?", "line or bar, and
   why?". A specific brief is the biggest token saver in the whole workflow. If the user
   doesn't know yet, suggest exploring first in Google Stitch (free, mobile works best) and
   coming back — see `knowledgebase/workflow.md` Stage 1.
4. If the named design system has no `ds-*` skills → suggest `/train-design-system` next.
   If the user has **no design system and no visual direction** (no palette, type or brand),
   say so in the brief and make the next step the `frontend-design` skill: propose a design plan,
   get approval, then save it as `ds-[slug]-*` skills. Skip this if the user already named a look.
5. Write the first `status.md` entry (today's date, "project created", next step).
6. Tell the user the next step: drop 2–4 reference screenshots in `projects/[slug]/refs/` and
   run `/research-refs [slug]`.
