# CRO Test Ideas Bank

Test ideas collected from past A/B tests, **anonymised** and grouped by page. Use it when
brainstorming what a screen should do before you design it.

- **Ideas only.** No client names, no results, no win/loss. An idea being here means it was
  worth testing, not that it won.
- Clients are described by industry (e.g. "supplements ecommerce", "RV rental marketplace").
- Source: ~60 tests built 2025–2026 (current experiments + older tests). Collected 2026-10-27.

## Files

| File | Page | Ideas |
|---|---|---|
| [homepage.md](homepage.md) | Homepage | Hero routing, category tiles, trust figures, guide links |
| [pdp.md](pdp.md) | Product page | Value props, benefits, gallery, video, reviews, sticky ATC, reassurance |
| [collection-search.md](collection-search.md) | Collection / search results | Map vs list, filters, search prompts, card images |
| [listing-booking.md](listing-booking.md) | Marketplace listing + booking flow | Price inclusions, date selection, booking review step |
| [cart-checkout.md](cart-checkout.md) | Cart, cart drawer, checkout | Cart cleanup, delivery bar, social proof, trust bundle |
| [lead-gen-landing.md](lead-gen-landing.md) | Lead-gen landing pages + quote funnels | Hero angles, objection boxes, price framing, form exposure |
| [content-blog.md](content-blog.md) | Blog / articles / long-form LPs | Newsletter capture, anchor menus, data tables |
| [navigation-sitewide.md](navigation-sitewide.md) | Nav, header, sitewide bars | Nav relabel, search bar, top bar |
| [test-design-tactics.md](test-design-tactics.md) | Any | How to structure treatments (ladders, position-only, isolation) |

## How each idea is written

```
### Idea name
- Site · Page · Device — where it was tried
- FUQ · Lever — which visitor question it answers, motivation or friction
- Problem — what was wrong with the page
- Idea — the change
- Arms — one spec per treatment:
    - T1 "Label": `[Screen] — [Viewport] — T1 [Label]`   ← suggested Figma frame name
      - On screen: what's in the frame, top to bottom
      - States: every state to design (empty/filled, open/closed, per market…)
- Design notes — things to get right when designing it
```

**Every test also gets a Control frame** (`[Screen] — [Viewport] — Control`), a copy of the
current page for reference. It isn't listed in each idea.

**`*(reconstructed)*` tag:** where an older test had code but no brief, the arm spec is a sensible
reconstruction, not the exact original. Treat tagged arms as suggestions.

**Placeholders:** `[N]`, `[X]`, `[Product]`, `[locals]` mark copy to replace with real values
for your project.

**FUQs** (the five questions every visitor needs answered): Understanding · Motivation ·
Difference · Trust · Urgency.
**Lever:** ↑ Motivation (clarity, proof, urgency) or ↓ Friction (clutter, unanswered questions, effort).

## Quick finder by FUQ

| FUQ | Look at |
|---|---|
| Understanding | PDP benefit blocks, lead-gen "how it works", booking inclusions, nav relabel |
| Motivation | Video visibility, motivation sliders, kit/bundle upsells, cost-of-waiting |
| Difference | Category value props, "why choose us" blocks, hero angles |
| Trust | Reviews higher, checkout trust bundle, verified rate, cred icons, reassurance under ATC |
| Urgency | Cost-of-waiting block, free-delivery progress bar |

## Adding ideas

When a new test is briefed, add it to the right page file in the same format. Strip client
names, people, URLs, IDs and exact client copy (use `[N]+ customers` style placeholders).
