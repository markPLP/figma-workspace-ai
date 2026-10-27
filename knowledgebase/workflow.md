# The AI Design Workflow — Stage by Stage

Adapted from "The Full AI Design Workflow" (UI Collective, youtube.com/watch?v=j_ZPV10bu54),
fitted to this workspace's skills.

> **On the Figma free plan / View seat?** Use `free-plan-workflow.md` instead. It has the
> same stages with almost no Figma MCP calls.

> The dream ("upload DS → prompt → perfect Figma file → one-click handoff → one-click build")
> does not exist yet. What works today is a **sequence of tools**, each used where it's strongest.

---

## Stage 0 — Foundation (once per design system)

**Goal:** Claude knows your variables, type styles and components, permanently.

1. Start from an existing design system (template kit or client library). **Don't** generate
   basic components or the variable library with AI — it takes ~6 min + ~5k tokens for one
   button set, misses variants (disabled, success/warning), and fails contrast checks. You then
   spend longer reverse-engineering it than learning to build it.
2. Make sure there's a **variables table** frame: name / light / dark / when-to-use.
3. Run `/train-design-system`. It trains in strict order:
   1. **Variables** (surface, text, icon, border — NOT type) → `ds-[x]-variables`
   2. **Type styles** + the variables inside them, desktop + mobile values → `ds-[x]-type`
   3. **Components**, one group at a time (form elements → navigation → data display), including
      **properties and variants** → `ds-[x]-components`
4. **Read the generated skills.** Don't assume they're right.

Why a separate type skill: if the AI drafts with a 15px paragraph and your scale only has 14/16,
nothing maps to a style when you apply the DS later — the text stays unstyled.

## Stage 1 — Explore (cheap, fast, internal only)

**Goal:** agree *what* goes on the screen — which data, widgets, layout — before spending tokens.

- **Google Stitch** — prompt the app idea, use *Generate → Variations* (refine / explore /
  reimagine). ~15–30s per result, effectively free. Mobile ≫ desktop quality. Output is mid-fi:
  good for stakeholder conversations, **not** for clients or devs.
- **Mobbin** — find 2–4 real screens that do something similar. Screenshot them.
- **ChatGPT image gen** — drop a screenshot in, "generate alternate options of a screen like
  this" — extra variety so your design isn't a clone of one app.
- Put screenshots in `projects/[p]/refs/`, run `/research-refs` → `refs.md`.

Output of this stage: a **specific** brief. Not "a dashboard" but "4 metric cards on top (AUM,
households, net flows, alerts), then a *line* chart of performance because trends matter more
than period comparison, then a full-width households table with search."

## Stage 2 — Draft (Claude, local)

**Goal:** a polished first draft that already follows the DS.

- `/generate-screen` builds `screens/[screen].html` using the ds-* skills + refs + brief.
- Prompt pattern that works: *"Using the reference examples attached, along with the variables,
  type styles and component skills, build a page like this using our design system. Do not copy
  the references 1:1. Here is the DS file if needed. Do not push to Figma yet."*
- Build **all** the screens of the flow before fixing small issues. Log issues to `fix-list.md`.

(Optional: Claude Design gives even more polished hi-fi concepts but is slow and burns weekly
usage fast. Hand off to Claude Code via its "Hand off to Claude Code" button when used.)

## Stage 3 — Push to Figma

**Goal:** a real Figma frame — auto layout, variables bound, text styles applied, component
instances.

- `/push-to-figma` — re-reads the ds-* skills and builds section by section via `figma-use` +
  `figma-generate-design`.
- Claude is more accurate than Codex at Figma attributes (auto layout, fill/hug) — push from Claude.
- Expect small misses (e.g. a shadow style not in any skill → not applied). Add those to the
  skills afterwards so they don't recur.

## Stage 4 — Refine (you, in Figma)

**Goal:** fix what's faster by hand.

- Spacing, alignment, swapping sections, nudging hierarchy → do it yourself in Figma.
- **Before** pulling back into any AI tool, clean up: every fill bound to a variable, every text
  layer on a style. Don't pay AI tokens to fix what Figma does in two clicks.
- `/audit-design` finds what you missed.

## Stage 5 — Iterate (only if there's a lot to change)

Decide by volume:
- **1–3 small changes** → just do them in Figma, or ask Claude directly. Not worth a round trip.
- **Many changes / multi-day iteration** → `/pull-from-figma`, iterate locally. If token budget
  is tight, do this round in **Codex** (≈3–4× fewer tokens, measured: 4 min / 17k tokens vs
  12 min / 38k tokens for the same edit) — give it the ds-* skills via `/export-skills`.
- When done → push to Figma again → polish → back to Claude for final/dev work.

## Stage 6 — Handoff

- `/handoff-docs` — component usage, spacing, states, accessibility (contrast, focus order,
  touch targets) per screen. AI doesn't know your usability rules unless told — review it.
- Developers build from Figma + the doc. "One-click build to production" isn't real; support
  the developer, don't replace them.
