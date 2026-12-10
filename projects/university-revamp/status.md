# Fictional University Revamp — Status Log

Newest entry on top. Claude appends here at the end of every session.

## 2026-12-10
- **Style guide:** built `Design System` page (page 22:2, frame 22:3). https://www.figma.com/design/QV4eHvmrp04wQdICXlH8rB?node-id=22-3 . 1 `use_figma` call (8 MCP calls total today).

- **Figma styles:** 49 paint + 72 text styles created and applied to all 16 frames (final audit: 0 unstyled); frames renamed `[Screen] — [Viewport] — v1`. 3 more `use_figma` calls (7 MCP calls total today).
- **Open:** text styles mirror the import exactly and could be consolidated; no components or variables yet.

- **Figma import:** all 16 frames, plain layers (no styles/components): https://www.figma.com/design/QV4eHvmrp04wQdICXlH8rB?node-id=1-2
  - Nodes 1:2-8:2 mobile, 9:2-16:2 desktop; order: home, programs, program, professor, events, campuses, search, notes.
  - 4 MCP calls used: create_new_file, create_session, html_to_figma, get_screenshot (9:2 only).
  - Next: user checks the frames; styles pass later (~3 calls). Rebuild: build.py, build_pages.py, export_figma.py.

- **Review:** all 16 drafts checked at 375 and 1440 (overflow, broken images, mobile tap targets). Figma import pending user OK. No Figma calls used.

- **Latest:** Home approved. Drafted the other 7 screens at 1440 and 375 (`python screens/build_pages.py`). Next: user review, then Figma.

- **Also:** added CC0 / public-domain photos to the Home program cards (credits in `refs/refs.md`).
- **Later:** generated `ds-university-*` skills; Home drafted at 1440 and 375 (`python screens/build.py`). Viewports decided: 1440 + 375. Next: user review, then the other 7 screens.

- **Done:** project created; brief copied in; 8 canvas screens and 4 photos saved to `source/`.
- **Figma frames:** none
- **Open issues:** see `fix-list.md`
- **Next:** generate `ds-university-*` skills from the brief and canvas, then draft Home in `screens/`.
