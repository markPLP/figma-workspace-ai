---
name: train-design-system
description: Teach Claude a Figma design system and save that knowledge as reusable ds-[slug]-variables, ds-[slug]-type and ds-[slug]-components skills. Trains in strict order — variables, then type styles, then components group by group. Use when the user says "train on my design system", "learn my DS", "set up a design system", or when a project's brief names a design system with no ds-* skills yet.
---

# /train-design-system

```
/train-design-system [slug] [--step=1|2|3|all]
```

Builds three project skills from a Figma design system so every future design uses its real
variables, text styles and components. Default `--step=all`, but **stop and let the user review
after each step** — they must read the output (the video's key warning: don't assume it's right).

## Step 0 — Setup

1. Load `figma:figma-use` before any `use_figma` call. Confirm the Figma MCP is connected
   (if a Figma call fails with an auth/connection error, tell the user to run `/mcp` → figma).
2. If `design-systems/[slug]/source.md` doesn't exist, copy `design-systems/_template/` and
   ask the user for the links it needs: DS file, variables-table frame, text-styles frame,
   component group pages, effect styles. Accept a bare file link and discover the rest, but
   confirm what you found before continuing.
3. If the DS has **no variables at all**, stop: recommend a template kit instead of
   AI-generating a variable library (see `knowledgebase/tool-choice.md`). Proceed only if the
   user insists, and flag the result as unreviewed.

## Step 1 — Variables → `ds-[slug]-variables`

Study the variables (from the table frame if present, AND the file's actual variable
collections via `use_figma` — the table can be out of date).

- Scope: **surface, text, icon, border** (+ spacing/radius if they exist as variables).
  **Exclude type styles and typography variables** — they get their own skill.
- Capture per variable: full name (exact Figma path), collection, light value, dark value,
  aliased-to, when to use / when not to use.
- If the table has no "when to use" column, infer from naming but mark inferred rows `(inferred)`.

Write:
```
design-systems/[slug]/variables-table.md
.claude/skills/ds-[slug]-variables/
├── SKILL.md       ← how to choose across the axes; which file to read when; hard rules
├── surface.md
├── text.md
├── icon.md
├── border.md
└── pairings.md    ← common combos (e.g. surface/brand + text/on-brand), contrast-safe pairs
```

## Step 2 — Type → `ds-[slug]-type`

Study every text style and the variables bound inside them (font family, size, line height,
weight, letter spacing) with **desktop and mobile values** if a responsive collection exists.

Write `design-systems/[slug]/type-scale.md` and `.claude/skills/ds-[slug]-type/SKILL.md`
containing: the full list of styles with exact Figma style names and values, the rule
"**never use a size/weight not in this list** — pick the nearest style", and typical usage
(page title, section heading, card title, body, caption, label) — mark usage as guidance
since type usage is rarely rigid.

## Step 3 — Components → `ds-[slug]-components`

**Sequence matters.** Ask the user for the group names (default: form elements → navigation →
data display). Study **one group fully before moving to the next.** When a component contains
nested atoms, note them and return to the parent — do not wander off.

For each component capture: exact component-set name + key, **all variant properties and
values, boolean/text/instance-swap properties**, nested atoms, when to use vs. similar
components, states (hover, focus, disabled, error).

Write:
```
design-systems/[slug]/components.md
.claude/skills/ds-[slug]-components/
├── SKILL.md            ← inventory table + decision rules (button vs link, tag vs badge…)
├── form-elements.md
├── navigation.md
└── data-display.md     ← one file per group the user named
```
Include in SKILL.md: "Always use instances. Never override radius/padding/colour on an
instance to match a reference. Missing pattern → flag `DS GAP`, don't fake it."

Also capture **effect styles** (shadows) — add them to the variables skill under
`effects.md`. Missing them means pushes won't apply shadows.

## Skill file rules

- `description:` frontmatter **must be under 1024 characters** (or the skill won't load).
  Format: `"[DS name] [variables|type|components]. Use whenever generating or pushing any
  design that uses the [DS name] design system."`
- SKILL.md is the index (short). Detail goes in the per-group MD files.
- Use exact Figma names — the push step looks them up by name.

## Finish

1. Update `source.md` → `Last trained: [today]`.
2. Smoke test: generate a tiny local widget (e.g. a pricing card) at
   `design-systems/[slug]/smoke-test.html` referencing all three skills by name. Tell the user
   to eyeball it against the DS.
3. Tell the user: **read the three SKILL.md files** and correct anything wrong — that review is
   what makes every future design better.
4. Mention `/export-skills [slug]` if they also use Codex or claude.ai.
