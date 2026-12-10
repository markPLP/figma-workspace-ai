# Which Tool When

| Situation | Use | Why |
|---|---|---|
| "What should this screen even contain?" | Google Stitch | Free, ~15s per idea, variations button. Mid-fi only. |
| Need visual references | Mobbin + ChatGPT image gen | AI works far better from images than descriptions |
| Polished first draft following the DS | Claude Code (`/generate-screen`) | Best design quality + best Figma attribute accuracy |
| Super-polished concept for a pitch | Claude Design | Senior-level look, but slow and ~8% weekly usage per screen |
| Put a design into Figma | Claude Code (`/push-to-figma`) | Better auto layout / fill / hug than Codex |
| Spacing, alignment, small layout moves | **You, in Figma** | Faster and free |
| One wrong colour or radius | Claude directly, or by hand | A Figma→Codex round trip costs more than the fix |
| Days of many small edits | Codex (with exported ds-* skills) | ~3–4× fewer tokens for iteration |
| Basic components (button, input, checkbox) | A template kit / by hand | AI is slow, misses variants, you won't understand the structure |
| Variable library | By hand (learn it once, ~3h) | AI misses key tokens (disabled, borders) and invents usage |
| Complex modules, dialogs, dashboards | Claude Code | This is where AI time is well spent |
| Image cleanup, cutouts, resizes, mockups, asset exports | Photopea (`/edit-in-photopea`) | Free, browser-based; Claude drives it visibly via chrome-scratch. Assets only, not DS screens |
| Social / marketing / pitch visuals, template-based work | Canva (`/edit-in-canva`) | Template-driven; not DS-bound. Product screens stay in Figma |

## Token budget habits

- Explore cheap (Stitch), draft expensive (Claude) — only once you know what you want.
- The more specific the brief + references, the fewer edit rounds. Every edit round costs.
- Batch fixes into `fix-list.md`; don't round-trip for single items.
- Pulling from Figma costs a lot of tokens — pull a **frame**, not a whole page/file.
- Name the skills to use in the prompt so Claude doesn't skip one and redo work.
