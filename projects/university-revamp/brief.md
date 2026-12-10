# Fictional University — Design Brief

## 1. Project overview
- **What it is:** A modern redesign of a custom WordPress university site ("Fictional University"). It's a practice project that may later become a sellable WordPress theme.
- **Source repo:** github.com/markPLP/university-site. The custom theme is `wp-content/themes/fictional-university-theme` and the custom post types are in `wp-content/mu-plugins/university-post-types.php`.
- **Stack:** WordPress custom theme (PHP templates + template-parts), custom post types, ACF (Advanced Custom Fields), WP REST API (custom routes), Google Maps (ACF map field), Glide.js slider, plus three custom plugins.
- **Design reference:** Claude Design canvas "Fictional University — Modern Redesign": https://claude.ai/artifact/JqebB7gCx9TiQ41Uih86mH
- **Look in one line:** a clean, confident, modern campus brand. Off-white background, deep navy ink, one warm yellow accent, big tight grotesque headlines, rounded cards and pill buttons, real campus photography under a navy fade.

## 2. Brand personality & voice
- Friendly, confident and welcoming. Plain language, short sentences, no academic jargon.
- The signature line is "Welcome. You'll like it here.", with "here." set in a yellow highlight box.
- Headlines are short statements: "What it's like to study here", "Programs taught by people who love them.", "Your next step", "Not sure which program fits?"
- CTAs are verbs: Find your major, Apply, Plan a visit, Ask a question, See events, View program.
- Never invent statistics. Use clear placeholders like [ADDRESS], [PHONE], [EMAIL], [DATE] and [NEW PROGRAM] until real content exists.

## 3. Logo
- **Mark:** a 34×34 px rounded square (radius 10 px), filled Navy #0B1F3A, with a Yellow #F4D35E capital "F" centred in it (Bricolage Grotesque 800, 18 px).
- **Wordmark:** "Fictional University" in Bricolage Grotesque 800, 20 px, Navy #0B1F3A, set 10 px to the right of the mark.
- **On dark (footer):** wordmark only, Bricolage Grotesque 800, 28 px, white.
- **Rules:** don't stretch it, don't recolour the mark, don't add effects, keep clear space of at least the mark's width around it, and always link it to the home page.

## 4. Colour palette

### Core
| Token | Hex | Use |
|---|---|---|
| navy-900 (Ink / Primary) | #0B1F3A | Main text, primary buttons, active nav pill, dark sections, footer, date badges |
| yellow-400 (Accent) | #F4D35E | Single brand accent: "Apply" button, highlight box, eyebrows on dark, active slider dot, featured card, blog panel, CTA strip |
| blue-600 (Link / Focus) | #2B5DA8 | Link hover, eyebrows on light, focus ring, icon tint |
| bg-50 (Page) | #F6F7F9 | Page background |
| white (Surface) | #FFFFFF | Cards, inputs, header buttons |

### Navy family (dark surfaces)
| Hex | Use |
|---|---|
| #15305A | Cards sitting on navy (program grid) |
| #12294A | Panels on navy (search overlay) |
| #22385A | Dividers / rules on navy |
| #1E3352 / #2A3E5C / #2F4A70 | Footer divider, icon-button borders on navy |

### Neutrals (light UI)
| Hex | Use |
|---|---|
| #E2E6EC | Card borders, header bottom border |
| #D5DBE3 | Input / outline-button borders |
| #EEF1F5 | Inner dividers |
| #F1F4F8 | Tag/chip background |
| #E8ECF1 | Segmented control track |
| #E8EEF7 | Light blue tint (icon tiles, letter badges) |

### Text
| Hex | Use |
|---|---|
| #0B1F3A | Headings, primary text |
| #33445C | Long-form body copy |
| #44546B | Intro / lead paragraphs |
| #5A6A80 | Secondary text, meta, captions (minimum for small text on white) |
| #C9D3E0 | Secondary text on navy |
| #E3E9F2 | Lead text on photos/navy |
| #9FB0C6 | Meta text on dark panels |

### Warm accents (use sparingly)
| Hex | Use |
|---|---|
| #F95738 | Small status dot only (from the original theme) |
| #C23B1C | Active "liked" button, selected map pin (passes contrast with white text) |
| #A3311A | Destructive text (Delete) |
| #FDEBE6 / #8A2E1A | Soft coral background + its text (warnings, "new" card) |
| #FCF3D2 / #FFF8DD | Pale yellow tints (icon tile, editing-note highlight) |
| #6B5300 / #3B3418 / #8A6A00 | Meta text / body text / icon stroke on yellow |

### Original theme palette (legacy, for reference)
Beige #FAF0CA · Main yellow #F4D35E (kept) · Main blue #0D3B66 (deepened to #0B1F3A) · Light orange #EE964B · Dark orange #F95738.

**Colour rules:** one accent (yellow) per view, never a second loud colour. Navy carries hierarchy. Yellow buttons always take navy text, never white. Body text on white keeps at least 4.5:1 contrast.

## 5. Typography
- **Headings / display:** Bricolage Grotesque (Google Fonts), weights 500 / 700 / 800, optical size 12–96. Fallback: sans-serif.
- **Body / UI:** Inter (Google Fonts), weights 400 / 500 / 600. Fallback: sans-serif.
- Google Fonts URL: `https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Inter:wght@400;500;600&display=swap`

### Type scale
| Role | Font / weight | Size | Line height | Letter spacing |
|---|---|---|---|---|
| Hero H1 (home) | Bricolage 800 | clamp(52px, 7vw, 104px) | 0.92 | -0.04em |
| Page H1 (archive/single banners) | Bricolage 700–800 | 64–88px | 0.95–0.98 | -0.035em |
| Section H2 | Bricolage 700 | 44–48px | 1.02–1.05 | -0.025em |
| Slide title | Bricolage 700 | 52px | 1.0 | -0.025em |
| Card-panel H2 | Bricolage 700 | 32–36px | 1.1 | -0.02em |
| Program card title | Bricolage 700 | 30–34px | 1.0 | -0.02em |
| Card / list title | Bricolage 700 | 20–26px | 1.2 | 0 |
| Eyebrow / kicker | Inter 600, UPPERCASE | 13px | — | 0.08em |
| Lead paragraph | Inter 400 | 19px | 1.55 | 0 |
| Body (long form) | Inter 400 | 18px | 1.7 | 0 |
| Body (cards) | Inter 400 | 15px | 1.5 | 0 |
| Nav links | Inter 500 | 15px | — | 0 |
| Buttons | Inter 600 | 14–15px | — | 0 |
| Meta / captions | Inter 500–600 | 13–14px | — | 0 |
| Date badge | Inter 600 12px month (yellow, 0.08em) + Bricolage 700 28–38px day | | 1.0 | |

Long-form text keeps a comfortable ~68-character line length (max-width ~640px).

## 6. Layout, spacing & shape
- **Container:** max-width 1280px, centred, 32px side padding. Design frame width 1440px.
- **Section rhythm:** 96px between major sections; 112px above the footer.
- **Gaps:** 4 / 8 / 10 / 12 / 16 / 20 / 24 / 32 / 40 / 48px.
- **Card padding:** 20–32px. Banners: 56px. Hero frame: 16px inset from the viewport edge.
- **Corner radius:** pills/buttons/chips 999px · hero & banners 28–32px · cards 20–24px · inner cards 16px · date badges & icon tiles 14–18px · inputs 12px · logo mark 10px.
- **Grids:** responsive `repeat(auto-fit, minmax(240–280px, 1fr))`; two-column splits use flex-wrap (content `flex: 999 1 560px`, sidebar `flex: 1 1 300px`) so they stack on mobile.
- **Shadows:** almost none at rest. Hover lift: `0 14px 30px rgba(11,31,58,.14)`. Floating popups (map label): `0 8px 24px rgba(11,31,58,.16)`.

## 7. Imagery
- Real campus photography (libraries, buses, food, people, city), not generic stock classroom shots.
- Current images from the theme `images/` folder: `library-hero.jpg` (home hero), `bus.jpg`, `apples.jpg`, `bread.jpg` (campus-life slider), plus professor portraits (`barksalot.jpg`, `meowsalot.jpg`).
- **Photo fades for text legibility:**
  - Hero (bottom-heavy): `linear-gradient(180deg, rgba(11,31,58,.30) 0%, rgba(11,31,58,.45) 45%, rgba(11,31,58,.92) 100%)`
  - Slider (left-heavy): `linear-gradient(90deg, rgba(11,31,58,.88) 0%, rgba(11,31,58,.55) 45%, rgba(11,31,58,.05) 100%)`
- Photos are `object-fit: cover` inside rounded frames (28–32px).
- Missing portraits fall back to initials on a tint (e.g. "DB" in #2B5DA8 on #DCE5F0, or #8A5A00 on #FCE9C2).
- **Icons:** simple inline line icons (24px viewBox, 2px stroke, currentColor). No emoji, no icon fonts in the new design.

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

## 11. Pages & WordPress template mapping
| Design page | WP template(s) | Key content |
|---|---|---|
| Home | front-page.php | Photo hero, audience strip, campus-life slider (`slider` CPT), 2 upcoming events, 2 blog posts, programs block, next-step cards |
| All programs | archive-program.php | Banner ("All Programs" / "There is something for everyone. Have a look around"), live filter, campus chips, program cards, pagination |
| Program (single) | single-program.php | Navy banner with professor/campus/next-event stats, `main_body_content`, related professors, related upcoming events, "Available at" campuses sidebar |
| Professor (single) | single-professor.php | Portrait (`professorPortrait`), like button (`like` CPT + REST), bio, "Subjects taught" pills |
| Events | archive-event.php + page-past-events.php | Upcoming / Past toggle, event rows, pagination |
| Campuses | archive-campus.php / single-campus.php | Campus list + Google Map (`map_location`), programs per campus |
| Search overlay | Search.js + /wp-json/university/v1/search | Results grouped by post type |
| My Notes | page-my-notes.php | Logged-in only; create/edit/delete private notes with a per-user limit |

## 12. Content model (for reference)
- **CPTs:** `event` (ACF `event_date`, `related_programs`), `program` (`main_body_content`, `related_campus`), `professor` (thumbnail sizes `professorLandscape`, `professorPortrait`; `related_programs`), `campus` (`map_location`), `note` (private, per-user, count limit), `like` (`liked_professor_id`), `slider` (`hero_image_banner`, `button1`, `button2`).
- **REST routes:** `university/v1/search`, `university/v1/manageLike` (POST/DELETE); custom REST fields `authorName` and `userNoteCount`.
- **Plugins:** "Are You Paying Attention" (quiz block), "Our Test Plugin" (word count / read time), Word Filter.

## 13. Do / Don't
**Do**
- Lead every page with one bold statement headline.
- Keep a single yellow accent per view and let navy do the structural work.
- Use rounded cards, pill buttons and generous whitespace.
- Put a clear next step (CTA) after major sections.
- Use real photos with the navy fade under any text.

**Don't**
- Don't use gradients as decoration (only as photo fades).
- Don't use drop shadows at rest, coloured left-border cards, emoji or icon fonts.
- Don't add a second bright accent colour.
- Don't set white text on yellow or on light orange.
- Don't invent statistics, testimonials or reviews.

## 14. How to use this brief (for Claude)
When building pages, components, CSS/SCSS or WordPress templates for this project:
1. Use these exact hex values, fonts, sizes, radii and spacing, and expose them as CSS custom properties (e.g. `--fu-navy-900`, `--fu-yellow-400`, `--fu-radius-card`).
2. Match the existing WordPress structure and field names above instead of renaming them.
3. Write copy in the brand voice from section 2.
4. Keep accessibility rules from section 10 in every component.

## 15. Workspace basics
- **Project slug:** university-revamp
- **Design system:** university (`ds-university-*` skills, not yet generated; source is sections 3–9 above)
- **Viewports:** desktop 1440 and mobile 375
- **Modes:** light only
- **Figma file (output):** https://www.figma.com/design/QV4eHvmrp04wQdICXlH8rB
- **Canvas snapshot:** `source/*.dc.html` (version 1796887756-13c1), photos in `source/img/`. These need the canvas runtime and don't render on their own; local drafts go in `screens/`.
