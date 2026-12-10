---
name: edit-in-photopea
description: Edit or prepare raster images (cutouts, cleanup, resize, mockups, format conversion, asset exports) in Photopea, driven visibly in the local browser via the chrome-scratch MCP so the user can watch. Use when the user asks to edit an image/PSD in Photopea or needs an image asset prepared before it goes into Figma.
---

# /edit-in-photopea

```
/edit-in-photopea <image-or-psd-path> "<what to change>" [--project=slug]
```

Photopea (https://www.photopea.com) is a free, browser-based Photoshop-like editor. It has no
API for Claude, so drive it through the **chrome-scratch** MCP (a visible Chrome window the user
can watch). Not DS-bound: use it for assets (photos, illustrations, mockups), not product screens.

## Setup
1. Load tools: `ToolSearch select:mcp__chrome-scratch__new_page,take_snapshot,take_screenshot,click,type_text,press_key,upload_file,wait_for,drag,evaluate_script`.
2. Read `projects/[name]/brief.md` if a project is given. Inputs live in `refs/` or `screens/`.
3. `new_page` → `https://www.photopea.com`. Tell the user the window is open so they can watch.

## Workflow
1. **Open the file**: File → Open (or `upload_file` on the file input). Take one snapshot to confirm.
2. **Edit** with menus/shortcuts (prefer `press_key` shortcuts and menu clicks over dragging):
   - Resize: Image → Image Size. Canvas: Image → Canvas Size.
   - Cutout: Select → Subject / Magic Wand, then Layer → Layer Mask.
   - Export: File → Export As → PNG/JPG/WEBP/SVG, then confirm the Save dialog.
3. Prefer `take_snapshot` (text a11y tree) to find elements; use `take_screenshot` only to check
   visual results, once per major step.
4. **Save output** into `projects/[name]/assets/` (create if missing) with a descriptive name,
   e.g. `hero-cutout.png`. Never overwrite the original — export a new file.
5. Append to `projects/[name]/status.md`: what was edited, output path, what's next.

## Scripting (optional, for repeatable edits)
Photopea runs Photoshop-style scripts (File → Scripts, or `app.activeDocument...` via the
console). Use for batch resizes/exports; test on one file first.

## Rules
- Ask before: overwriting any file, logging in, anything paid/ad-gated.
- Photopea shows an ad/offer dialog on first load — dismiss it, don't click through offers.
- Files are processed locally in the browser; nothing is uploaded to Photopea's servers.
- Downloads land in the browser's download folder — move them into the project afterwards.
- Log quirks in `knowledgebase/learnings/photopea-canva-browser.md`.
