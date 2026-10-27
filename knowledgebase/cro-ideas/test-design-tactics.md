# Test Design Tactics

Ways to structure treatments that recurred across tests. They're useful when planning how many
screen variants to design.

| Tactic | What it is | Example |
|---|---|---|
| **Position-only test** | Same block, same copy, different placement. Copy must be word-for-word identical or the result is about wording. | Value-prop block in the buy box vs in the description; calculator in the buy box vs original spot |
| **Ladder / nested arms** | Each treatment contains the previous one: Control → T1 → T2. Compare neighbours to read each layer alone. | Cart reviews → reviews + save-quote CTA; hero declutter → declutter + product tiles |
| **Isolate one variable** | Fix everything but one line or box. | Sub-headline only; objection box only |
| **Light vs full version** | The same change in two strengths. | Full cart clean-up vs reorder only |
| **Remove it entirely** | One arm drops the element to test whether it earns its place. | PDP landing hero removed; value props removed |
| **Same change, different trigger** | The same UI shown at a different moment (split into separate tests). | Inclusions bar from page load vs after the booking widget opens |
| **Reinstate / isolation** | Put back one element a winning redesign removed. | Media section back on a redesigned homepage |
| **Non-inferiority** | Ship it for another reason (SEO, ops) as long as conversion doesn't drop. | Guide links pointing to pillar pages |
| **Bundle test** | Many small changes shipped as one treatment, to find out whether the theme matters. | 7-change checkout trust bundle |
| **Angle test** | 3–5 versions of the same slot, each a different persuasion angle. | Hero angles: risk, exclusivity, network, free, instruction |
| **Iteration** | Builds on an earlier test's insight (e.g. a busy hero after previous additions). | Simplify the hero + add low-cost framing |

## Design implications

- **Mobile-only is common.** Most lead-gen and many PDP/cart tests are mobile only, so design mobile first and add desktop only if it's in scope.
- **Design every state** a treatment can be in: empty/filled, threshold met/not met, logged in/out, single/dual tool, per market and language.
- **Name each treatment** with a short label ("Price first", "Value first") that describes the one thing that changes.
- **Keep the control honest.** If the live page already includes earlier test changes, design on top of them.
