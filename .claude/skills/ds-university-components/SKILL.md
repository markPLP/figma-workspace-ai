---
name: ds-university-components
description: University DS components and rules. Use whenever generating or pushing any design that uses the University design system.
---

# University DS — Components

In HTML drafts mark components with `data-ds="Name"`. Never override radius, padding or colour.

## 3. Logo
- **Mark:** a 34×34 px rounded square (radius 10 px), filled Navy #0B1F3A, with a Yellow #F4D35E capital "F" centred in it (Bricolage Grotesque 800, 18 px).
- **Wordmark:** "Fictional University" in Bricolage Grotesque 800, 20 px, Navy #0B1F3A, set 10 px to the right of the mark.
- **On dark (footer):** wordmark only, Bricolage Grotesque 800, 28 px, white.
- **Rules:** don't stretch it, don't recolour the mark, don't add effects, keep clear space of at least the mark's width around it, and always link it to the home page.

## 8. Components
- **Header:** white-ish translucent bar `rgba(246,247,249,.94)`, sticky on home, 1px #E2E6EC bottom border. Logo left; nav pills centred (About, Programs, Events, Campuses, Blog); the active item is a navy pill with white text. Right side: 44px circular search button, "Log in" text button, yellow "Apply" pill. Logged-in state: yellow "My notes" pill and an avatar "Log out" pill.
- **Buttons:**
  - Primary: navy fill, white text, pill, 14–15px Inter 600, padding 14×22.
  - Accent: yellow fill, navy text (Apply, Learn more).
  - Outline: 1px #D5DBE3 on light / 1px rgba(255,255,255,.35–.5) on dark.
  - Icon button: 44–52px circle with a 1px border.
  - Minimum touch target is 44px.
- **Search bar:** white pill with a search icon, borderless input and a navy "Find your major" button inside.
- **Audience pathways ("I'm a…"):** a 4-up strip inside the hero (Future student, Current student, Faculty & staff, International applicant). Translucent navy cells with 1px white-alpha dividers; each shows a small label, a bold title and an arrow.
- **Eyebrow:** 13px uppercase label above section titles (blue on light, yellow on dark).
- **Date badge:** navy rounded tile with a yellow month and a large white day. Past events use a grey tile (#E8ECF1 / #44546B).
- **Event row:** date badge + title + excerpt + program/campus tags + circular arrow button, in a white card.
- **Blog card:** on the yellow panel; white-alpha card (`rgba(255,255,255,.6)`) with brown meta text.
- **Program card:** white with border; the featured/first card is inverted (navy or yellow). Letter badge, name, professor count, campuses, "View program →".
- **Professor card:** portrait on top, name + like count below.
- **Like button:** pill with heart icon and count; liked state is filled #C23B1C with white text.
- **Filters:** chips (pill, white/bordered; selected = navy). Segmented tabs (Upcoming / Past events) on a #E8ECF1 track; the selected tab is white.
- **Pagination:** 44px circles; the current page is navy.
- **CTA strip:** a yellow rounded band with a headline, a line of copy and navy + outline buttons.
- **"Your next step" cards:** white cards with a coloured icon tile (blue / yellow / coral) for Plan a visit, Apply now and Ask a question.
- **Map (campuses):** a campus list on the left with numbered navy pins on the map; the selected campus gets a 2px navy border, a #C23B1C pin and a white popup label.
- **Search overlay:** full-screen navy, huge 56px Bricolage input, results grouped in #12294A panels (General info, Programs, Professors, Campuses, Events).
- **My Notes:** a "New note" form card (labelled inputs, a "2 of 4 used" counter, a coral note-limit warning) plus a note grid. The note being edited is highlighted pale yellow with a yellow border.
- **Footer:** navy; wordmark + contact placeholders; Explore / Learn / Connect columns; 44px circular social buttons; copyright row above a #1E3352 divider.

## 9. Motion & interaction
- Card hover: `translateY(-4px)` + hover shadow, 0.2s ease.
- Link arrows nudge `translateX(4px)` on hover.
- Slider photo zooms slowly to `scale(1.04)` over 6s on hover.
- Slider: dots (the active dot is a 28px-wide yellow pill), prev/next buttons and a "1 / 3" counter.
- Keep motion subtle; respect `prefers-reduced-motion`.

## 10. Accessibility
- Focus ring: `outline: 3px solid #2B5DA8; outline-offset: 3px` (yellow #F4D35E on the navy search overlay).
- Text contrast is at least 4.5:1. Never put white text on #F95738; use #C23B1C instead.
- Use real `<button>`, `<a href>`, `<input>` + `<label>`. Icon-only buttons get an `aria-label`. Use `aria-pressed` for toggles, `aria-current` for active nav/pagination, and alt text on photos.
- Minimum 44px touch targets; layouts stack at phone width.

## Mobile (375)
Header: logo, search icon button and menu icon button; nav, Log in and Apply move into the menu. Grids, button rows and the audience strip stack to one column.
