---
name: research-refs
description: Analyse reference screenshots (Mobbin, ChatGPT-generated, Stitch exports, competitor apps) in a project's refs/ folder and write refs.md — what to borrow, common patterns, and a synthesised direction that copies no single reference. Use when the user adds reference images or says "look at these references / inspiration".
---

# /research-refs

```
/research-refs [project] [screen?]
```

1. List images in `projects/[project]/refs/`. Fewer than 2 → tell the user: the AI finds
   synergies between multiple examples; one example gets copied. Suggest Mobbin, or ChatGPT
   ("generate alternate options of a screen like this") to add variety. Proceed if they insist.
2. Read each image. For each, record in `refs.md`: source (ask if unknown), layout structure,
   hierarchy, data shown, notable components/patterns, what to borrow, what to skip.
3. Write **Common patterns** (what 2+ refs share — these are proven conventions) and
   **Our direction**: a synthesis mapped to the project's design system — name which ds
   components would realise each pattern, and list patterns the DS can't express as `DS GAP`
   in `fix-list.md`.
4. If the refs suggest content the brief doesn't specify (e.g. "all refs show a search bar"),
   ask whether to add it to `brief.md`.
5. Never describe the plan as "recreate [app]". The output is inspiration, not a template.
