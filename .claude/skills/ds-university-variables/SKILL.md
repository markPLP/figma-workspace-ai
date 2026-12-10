---
name: ds-university-variables
description: University DS variables (colour, spacing, radius, shadow, photo fades). Use whenever generating or pushing any design that uses the University design system.
---

# University DS — Variables

Light mode only. CSS custom properties use the `--fu-` prefix.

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

