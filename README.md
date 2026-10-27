# Figma Workspace AI — Quick Start

A Claude Code workspace for designing in Figma with AI. You describe what you want, give it
reference images, and it builds Figma frames that use **your** design system's variables, text
styles and components.

Open this folder as its own Claude Code workspace (`cd E:\work-project\figma-workspace-ai` →
`claude`) so it reads this workspace's `CLAUDE.md` instead of another project's.

---

## First-time setup (≈15 min)

1. **Figma plugin** — already enabled in your Claude Code (`figma@claude-plugins-official`).
2. **Connect Figma** — in Claude Code run `/mcp`, choose `figma`, sign in through the browser.
   Test it: paste any Figma link and ask "what's in this file?"
3. **Get a design system into Figma.** Don't build one with AI. Pick one:
   - A free kit from Figma Community (search "design system" — choose one that uses
     **variables** and has light/dark modes)
   - A paid kit ($50–150) — usually much more complete
   - Your client's existing Figma library
4. **Make a variables table** inside that Figma file (one frame): `name | light value |
   dark value | when to use`. Many kits already include one. This is what the AI learns from.
5. **Train Claude on it:** `/train-design-system` → it walks you through 3 steps and creates
   skills Claude reuses in every future session.

## Your first design

```
/new-project fintech-advisor-app
```
Fill in `projects/fintech-advisor-app/brief.md` (or let Claude interview you), then:

```
/research-refs fintech-advisor-app          ← drop 2–4 screenshots into refs/ first
/generate-screen fintech-advisor-app dashboard
```
Open the local draft in your browser. Happy? Then:

```
/push-to-figma fintech-advisor-app dashboard <figma-file-or-page-link>
```
Tweak it by hand in Figma (spacing, alignment — this is faster by hand). Then:

```
/audit-design <figma-frame-link>            ← catches raw hex, wrong styles, detached instances
/pull-from-figma fintech-advisor-app dashboard <figma-frame-link>   ← if you'll iterate more in AI
/handoff-docs <figma-frame-link>            ← when it's ready for a developer
```

---

## The workflow in one picture

```
 EXPLORE (cheap)        DRAFT (Claude)           REFINE (you)        AUDIT + HANDOFF
 ───────────────        ──────────────           ────────────        ───────────────
 Google Stitch     →    /generate-screen    →    Figma, by hand  →   /audit-design
 ChatGPT images         (local HTML, uses        (layout, spacing)   /handoff-docs
 Mobbin refs             ds-* skills)                 ↑    │
 /research-refs              │                        │    ▼
                        /push-to-figma ───────────────┘  /pull-from-figma → iterate in AI
                                                          (Codex if lots of changes)
```

Details: `knowledgebase/workflow.md`. Which tool when: `knowledgebase/tool-choice.md`.
New to Figma concepts (auto layout, variables, components)? `knowledgebase/figma-basics.md`.

## Optional external tools

| Tool | Use it for | Cost |
|---|---|---|
| **Google Stitch** (stitch.withgoogle.com) | Very early mid-fi ideas — what data/widgets, which layout. Mobile works far better than desktop. | Free |
| **ChatGPT image gen** | "Generate alternate options of a screen like this" — extra reference variety | Included in ChatGPT plan |
| **Mobbin** | Real-app screenshot library — your best source of references | Paid |
| **Claude Design** | Very polished hi-fi concepts. Slow, and its weekly usage limit is small (~8% per screen) | Claude plan |
| **Codex** | Long rounds of many small edits — uses ~3–4× fewer tokens than Claude for iteration, but weaker first drafts. Use `/export-skills` to give it your DS skills. | ChatGPT plan |

## Skills

| Skill | What it does |
|---|---|
| `/new-project` | Create a project folder + brief |
| `/train-design-system` | Teach Claude your design system (variables → type → components) |
| `/research-refs` | Analyse reference screenshots; note what to borrow |
| `/generate-screen` | Build a local HTML draft using your DS |
| `/push-to-figma` | Turn the draft into a real Figma frame with variables/styles/instances |
| `/pull-from-figma` | Sync your manual Figma edits back into the local draft |
| `/audit-design` | Check a Figma frame for design-system violations, offer fixes |
| `/handoff-docs` | Generate usage, spacing and accessibility notes |
| `/export-skills` | Zip your `ds-*` skills for Codex or claude.ai |

---

## Running the workspace (day to day)

**Start a session**
```
cd E:\work-projectigma-workspace-ai
claude
```
Claude reads `CLAUDE.md` automatically. Then tell it which project you're on, or run
`/new-project <name>` for a new one. It reads `projects/<name>/brief.md` and `status.md` first.

**Current mode: free plan.** The Figma account is Starter with a View seat (about 6 Figma MCP
calls a month), so follow `knowledgebase/free-plan-workflow.md`: draft screens as local HTML, open
them in a browser, then rebuild in Figma by hand (or import, about 1 call per screen). Claude asks
before every Figma call and logs it in the project's `status.md`. Upgrade the plan and the full
pipeline above applies.

**Where things live**

| Folder | What it holds |
|---|---|
| `projects/<name>/` | `brief.md`, `status.md` (running log), `refs/` (screenshots, gitignored), `screens/` (HTML drafts), `fix-list.md` |
| `design-systems/<slug>/` | `source.md` + preview. Trained into `.claude/skills/ds-<slug>-*` |
| `knowledgebase/` | workflow, tool choice, Figma basics, prompt patterns, learnings |
| `knowledgebase/cro-ideas/` | anonymised CRO test ideas by page, with per-treatment design specs |

**Using the CRO ideas bank**
1. Open the page file that matches your screen (`pdp.md`, `cart-checkout.md`, `lead-gen-landing.md`…).
2. Pick an idea. Each treatment lists a Figma frame name, what's on screen and the states to design.
3. Ask Claude, e.g. *"Use the mobile cart clean-up idea from cro-ideas for the checkout screen in
   finance-tracker"*. It will draft T1/T2 plus a Control frame.
4. Ideas only, no results. They're starting points. Add new ones in the same format and keep them
   anonymised (industry descriptors, no client names, URLs or IDs).

**Ending a session:** Claude appends to the project's `status.md` (done, Figma links, next) and
offers to save anything non-obvious to `knowledgebase/learnings/`.

**Backup:** this folder is a git repo (local only). Commit after a work session:
`git add -A && git commit -m "..."`. Images are gitignored on purpose.
