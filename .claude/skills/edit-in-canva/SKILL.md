---
name: edit-in-canva
description: Create or edit designs in Canva (social posts, pitch visuals, marketing assets, template-based layouts), driven visibly in the local browser via the chrome-scratch MCP so the user can watch. Use when the user asks to make or edit something in Canva.
---

# /edit-in-canva

```
/edit-in-canva "<what to make or change>" [--template=<url-or-search>] [--project=slug]
```

Canva (https://www.canva.com) is for **marketing/social/pitch assets and template-based work**.
It is NOT for product screens — those stay in Figma with the project's `ds-*` skills.

## Setup
1. Load tools: `ToolSearch select:mcp__chrome-scratch__new_page,take_snapshot,take_screenshot,click,type_text,press_key,upload_file,wait_for,drag,fill,evaluate_script`.
2. Read `projects/[name]/brief.md` / `status.md` if a project is given.
3. `new_page` → `https://www.canva.com`. Tell the user the window is open so they can watch.
4. **Login**: the scratch profile is separate from the user's Chrome. If not signed in, STOP and
   ask the user to log in themselves in the window (never type their credentials). The session
   persists afterwards.

## Workflow
1. Start from a design size/template: Create a design → pick a size, or open the given template/URL.
2. Upload assets via the Uploads tab (`upload_file`) from `projects/[name]/assets/` or `refs/`.
3. Edit text, colours, images with clicks and `type_text`. Prefer `take_snapshot` to find
   elements; `take_screenshot` once per major step to verify.
4. Colours/fonts: use the brief's brand values (hex + font). Don't invent a palette.
5. Export: Share → Download → PNG/PDF/etc. Move the file into `projects/[name]/assets/`.
6. Append to `status.md`: what was made, the Canva design link, output path, what's next.

## Alternative: Canva MCP connector
Canva offers an official MCP connector (create/edit/export designs without the browser). If the
user adds it, prefer it for the edits and keep the browser only when they want to watch. Check
`ToolSearch canva` for available tools before starting.

## Rules
- Ask before: publishing/sharing links, deleting designs, using paid ("Pro") elements, or
  any login/checkout step.
- Canva's UI changes often and the editor is heavy — expect slower, flakier runs than Photopea;
  re-snapshot after every navigation.
- Log quirks in `knowledgebase/learnings/photopea-canva-browser.md`.
