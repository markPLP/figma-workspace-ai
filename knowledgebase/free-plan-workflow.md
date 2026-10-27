# Free-Plan Workflow (Figma Starter / View seat)

**This is the active workflow for this workspace** while the Figma account is on the
**Starter plan with a View seat** (checked with `whoami` on 2026-10-27).

Why it exists: Figma limits MCP use on Starter plans and View/Collab seats to a very small number
of tool calls (about 6 per month, per Figma's rate-limit docs:
https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/). A normal `/push-to-figma`
needs dozens of `use_figma` calls, so the standard pipeline in `workflow.md` doesn't fit. This
version keeps the same stages but moves almost all of the work local.

> **HTML is the draft, Figma is the deliverable.** The local HTML screen is a visual mockup built
> only from design-system values. It is never a website or production code, and it is thrown
> away once the Figma frame exists.

---

## The pipeline

| Stage | What happens | Figma MCP calls |
|---|---|---|
| 0. Foundation | Duplicate a free Community UI kit (Untitled UI free, Shadcn UI kit, Material 3) into your drafts. Screenshot its **variables panel**, **text styles** and **main components** into `design-systems/[slug]/`. `/train-design-system` trains from those screenshots, not from the MCP. | 0 |
| 1. Explore | `/new-project` → brief. Add 2–3 reference screenshots to `refs/`, then `/research-refs`. | 0 |
| 2. Draft | `/generate-screen` builds `screens/[screen]-[viewport].html` using DS values only. Review in the browser and iterate here as much as needed. | 0 |
| 3. Into Figma | **Option A (default):** rebuild by hand in Figma from the HTML draft, using the kit's real components and variables. **Option B:** import the HTML (about 1 call per screen); you get plain layers, then swap in kit components by hand. | 0 (A) / ~1 per screen (B) |
| 4. Refine | Polish in Figma by hand. | 0 |
| 5. Iterate | Describe or screenshot the Figma changes so the local draft can be updated. Use `/pull-from-figma` only if the call budget allows. | 0–1 |
| 6. Handoff | `/handoff-docs` from screenshots, not MCP reads. | 0 |

## Rules for Claude on this plan

- **Ask before any Figma MCP call** and say what it costs ("this uses 1 of your ~6 monthly
  calls"). Never loop over `use_figma` or take verification screenshots on your own.
- Prefer **screenshots the user provides** over `get_screenshot`, `get_variable_defs` or
  `get_metadata`.
- Still build drafts **strictly from the ds-* skills**. Accurate values are what make a
  hand-rebuild or import map cleanly onto the kit.
- Make drafts easy to rebuild by hand: clear sections, consistent spacing, and component names
  that match the kit (add an HTML comment like `<!-- Button / Primary / md -->`).
- Log in `status.md` every Figma call used, with the date, so the monthly budget stays visible.

## When to switch back to the full workflow

With a paid plan and a **Full or Dev seat**, use `workflow.md` as written: MCP-based training
and `/push-to-figma` with bound variables and component instances. Re-run `whoami` to confirm
the seat first.
