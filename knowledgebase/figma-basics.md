# Figma Basics for AI-Assisted Design

The minimum you need to judge whether the AI built something *properly* — not just whether it
looks right.

## Frames & auto layout
- **Frame** = a container (like a `<div>`). Screens are top-level frames.
- **Auto layout** (Shift+A) = the frame arranges children in a row or column with fixed gap and
  padding — like CSS flexbox. Everything AI pushes should be auto layout. If you can't drag an
  item and have the others reflow, it isn't.
- **Resizing per child:**
  - **Fixed** — exact width/height.
  - **Hug contents** — shrinks to fit what's inside (buttons, tags).
  - **Fill container** — stretches to the parent (cards in a row, full-width sections).
  - Common AI mistake: everything Fixed → the design breaks when you resize the screen.

## Variables (design tokens)
Named values (colour, number, string) you bind to properties instead of typing raw values.
Typical 3-tier structure:
1. **Brand / primitives** — raw values: `blue/500 = #2563EB`. Never applied directly.
2. **Alias** — meaning: `primary = blue/500`, `error = red/500`. Modes here = multiple brands.
3. **Mapped / semantic** — where it's used: `surface/default`, `text/subtle`,
   `border/focus`, `icon/error`. Modes here = light/dark. **This is what designs bind to.**

Check: select a layer → Fill shows a variable chip (not a hex) → it's bound. Raw hex = violation.

## Styles
- **Text styles** — font, size, line height, weight (`H1`, `Body/Medium`). Can contain variables
  (e.g. size changes between desktop/mobile modes).
- **Effect styles** — shadows, blurs. **Colour styles** — older alternative to colour variables.
- Text layer without a style = violation.

## Components
- **Component** (main, ◆ purple) — the master. **Instance** (◇) — a linked copy.
- **Variants** — versions in one set: `Type=Primary, Size=Md, State=Disabled`.
- **Properties** — toggles/text/instance-swap on an instance (show icon, label text).
- **Detached instance** — a copy that lost its link. Changes to the master no longer reach it.
  AI sometimes builds "lookalikes" from raw shapes instead of instances — `/audit-design` catches it.
- **Atoms → molecules** — small components (icon, label) nested in bigger ones (input field).

## Pages & organisation
Keep: a `Design System` page (or separate library file), a `Working` page for AI pushes, and a
`Final` page for approved frames. Never let the AI push straight onto `Final`.

## Links the AI needs
Right-click a frame → *Copy link to selection*. The `node-id` in the URL tells the AI exactly
which frame. A file link (no node-id) makes it search the whole file — slower and more tokens.
