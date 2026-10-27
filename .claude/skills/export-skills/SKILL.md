---
name: export-skills
description: Package a design system's ds-[slug]-* skills into separate zip files (with all sub-files) so they can be installed in Codex, claude.ai (Customize → Skills) or another machine, keeping every tool on the same design system. Use when the user wants to move or share design-system skills to Codex/claude.ai.
---

# /export-skills

```
/export-skills [slug]
```

1. Find `.claude/skills/ds-[slug]-*/`. None → suggest `/train-design-system [slug]`.
2. Check each SKILL.md `description` is < 1024 characters (claude.ai rejects longer ones) —
   shorten if needed and tell the user.
3. Create one zip **per skill**, each containing the skill folder at its root
   (`ds-[slug]-variables/SKILL.md`, `…/surface.md`, …), into `exports/` (gitignored).
   On Windows use PowerShell `Compress-Archive -Path .claude\skills\ds-[slug]-variables -DestinationPath exports\ds-[slug]-variables.zip -Force`.
4. Tell the user how to install:
   - **claude.ai / Claude desktop:** Customize → Skills → upload each zip.
   - **Codex:** attach the zips in a Codex chat and ask it to create the skills from them.
5. Remind them: re-export after re-training, or the tools drift apart.
