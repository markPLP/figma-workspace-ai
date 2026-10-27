# Product Page (PDP) Ideas

## Value proposition & benefits

### Category-specific badges + benefit bullets in the buy box
- **Site:** At-home beauty ecommerce; building-materials ecommerce · PDP · All devices
- **FUQ:** Difference, Understanding · **Lever:** ↑ Motivation
- **Problem:** PDPs don't say why *this* product suits *this* need. Hesitation sits right at the buy box.
- **Arms:**
  - **T1 "Badges + Bullets"**: `PDP Buy Box — Mobile/Desktop — T1 Badges`
    - On screen: below the price: 2 icon badges side by side (icon + 2-word label) → 4 benefit bullets (check icon + one line each). Optional: underline the review count so it reads as a link.
    - States: short vs long product title; a group with only 1 badge; a bullet with an inline link.
  - **T2 "Kit Upsell"**: `PDP — Mobile/Desktop — T2 Kit Upsell`. See *Kit / bundle upsell section* below.
  - **T3 "Combined"**: `PDP — Mobile/Desktop — T3 Combined`. T1 + T2 together.
- **Design notes:** Bullet 1 = the most valuable point and bullet 4 = the second most valuable, because the middle gets skimmed. Make it a component with slots: badge × 2, bullet × 4.

### Same value-prop block, different position
- **Site:** Building-materials ecommerce · PDP · All devices
- **FUQ:** Difference · **Lever:** ↑ Motivation
- **Arms:**
  - **T1 "Buy box"**: `PDP — Mobile/Desktop — T1 In Buy Box`. 2 badges + 4 bullets directly under the price, above the size/length selectors.
  - **T2 "Description"**: `PDP — Mobile/Desktop — T2 Highlights`. The same block, titled "Product Highlights", at the top of the description section.
- **Design notes:** Use the same component instance in both and only move it.

### Benefit block near the top + collapse the long description
- **Site:** Supplements ecommerce · PDP · Mobile
- **FUQ:** Understanding, Difference · **Lever:** ↓ Friction
- **Problem:** Brand talk and benefits are mixed together and buried in open accordions.
- **Arms:**
  - **T1 "Accordion below"**: `PDP — Mobile — T1 Accordion Below`
    - On screen: buy box → **benefit block** (product image, headline, subhead, 5–7 icon bullets on a light tinted background) → **"why choose us" block** (no title, visually distinct, holding 3–4 brand proof points + a slim partner-logo scroller) → accordions, all collapsed.
    - States: a product with 5 bullets vs 7; accordion collapsed / one open.
  - **T2 "Accordion above"**: `PDP — Mobile — T2 Accordion Above`. The same blocks, but the collapsed accordions sit directly under ATC, above the benefit block.
- **Design notes:** Both arms include the small fix that shrinks the "payments powered by…" row onto one line. Design one product first for sign-off, then copy it to the rest.

### Rewrite the top claim: credibility vs benefits
- **Site:** Supplements ecommerce · PDP · All devices
- **FUQ:** Trust vs Motivation · **Lever:** ↑ Motivation
- **Arms (shared top: title on one line, tighter spacing, subtitle, 3 static pills, 3 credential icons):**
  - **T1 "Cred + How it Works"**: `PDP Top — Mobile/Desktop — T1 Cred`
    - On screen: shared top → mechanism body copy ("how it works", with a clinical-trial citation) → a static row of credibility logos (no slider).
  - **T2 "Benefits + Quote"**: `PDP Top — Mobile/Desktop — T2 Benefits`
    - On screen: shared top → a benefits list (5 check items) → one featured testimonial card (stars, quote, name + country).
  - States for both: the longest product title still fits on one line at 375px.

### Declutter the hero: price first vs value first vs no value props
- **Site:** Art prints ecommerce · PDP · Mobile-first
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Shared across arms:** varied text weights (only title + price bold), rating under the title, the long description collapsed behind a "Full description" link, upsell callouts removed.
- **Arms:**
  - **T1 "Price first"**: `PDP Hero — Mobile — T1 Price First`. Title → rating → price + tax line → value props (3 icon rows: origin "Handcrafted in [country]", quality, delivery) → short description → selectors.
  - **T2 "Value first"**: `PDP Hero — Mobile — T2 Value First`. Title → rating → value props → short description → price, moved down beside the size/finish selector.
  - **T3 "No value props"**: `PDP Hero — Mobile — T3 No Value Props`. Title → rating → price → description → proof. No value-prop rows.
- **Design notes:** Origin and tax text change by region, so design them as variable text (with a "Handcrafted locally" fallback). Keep the collector-offer line and its tooltip.

### Paid-traffic landing hero on the PDP
- **Site:** Art & map prints ecommerce · PDP · Mobile, first-time ad arrivals only
- **FUQ:** Difference, Trust · **Lever:** ↑ Motivation
- **Shared block:** review-score bar (stars + score + count) → sharp headline → one review card → "Made in [country]" line → "As seen in" press-logo strip.
- **Arms:**
  - **T1 "Difference + Quality"**: `PDP Landing Hero — Mobile — T1 Quality`. The review card praises print and paper quality.
  - **T2 "Difference + Gift"**: `PDP Landing Hero — Mobile — T2 Gift`. The review card is about giving it as a gift.
  - **T3 "Standard PDP"**: `PDP — Mobile — T3 No Hero`. The landing section is removed and the page starts at the gallery.
- **Design notes:** Use different review copy per product line (maps vs art).

### Product checklist ("what you'll need")
- **Site:** Building-materials ecommerce · PDP · All devices
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Checklist"** *(reconstructed)*: `PDP — All — T1 Checklist`. A card titled "What you'll need" with 4–6 checklist rows (thumbnail, part name, short "why"), each linking to the part.
  - **T2 "Checklist restyled"** *(reconstructed)*: `PDP — All — T2 Checklist Alt`. The same content, compact: plain text rows with tick icons and no thumbnails.

### Kit / bundle upsell section
- **Site:** At-home beauty ecommerce · PDP · All devices
- **FUQ:** Motivation · **Lever:** ↑ Motivation (AOV)
- **Arms:**
  - **T1 "Kit upsell"**: `PDP — Mobile/Desktop — T1 Kit Upsell`
    - On screen: a "Why customers choose us?" pill CTA in the buy box, anchoring to a "[Result] at home, for everyone" section of 4–5 cards (bundle, lamp, remover, peel-off…). Each card has an image, title, one line and a CTA.
    - States: the card for the product being viewed is hidden; a card with no CTA; mobile horizontal scroll vs desktop grid.

## Tools & helpers

### Surface a useful tool at the moment of decision
- **Site:** Building-materials ecommerce · PDP · All devices
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Problem:** A calculator that produces the exact component list gets almost no engagement, because it sits far from the buy box.
- **Arms:**
  - **T1 "Calculator in buy box"**: `PDP Buy Box — Mobile/Desktop — T1 Calc Card`
    - On screen: a card under the ATC: illustration (left), title "Unsure what you need?", 2-line description, a grey "Calculate →" button.
    - States: single tool (1 button) / dual tool (2 buttons labelled by material).
  - **T2 "Below CTA, original spot"**: `PDP Content — Mobile/Desktop — T2 Calc Card`
    - On screen: the improved card in the content column. Layout differs: illustration on the right, roomier padding, larger title. On mobile it's full-bleed with a top and bottom rule only.
    - States: single / dual.
  - **T3 "Minimal"**: `PDP Buy Box — Mobile/Desktop — T3 Calc Button`
    - On screen: just a full-width outlined button "Use [tool] →" under the ATC. For dual tools: a light-grey panel with a "Use [tool]" label and 2 outlined buttons sharing the row.
    - States: button default / hover (fill).
- **Design notes:** Use neutral grey for everything so it never competes with the ATC colour. Keep the title copy identical in T1 and T2.

## Media

### Mobile gallery thumbnails instead of dots
- **Site:** Supplements ecommerce · PDP · Mobile
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Gallery thumbnails"**: `PDP Gallery — Mobile — T1 Thumbnails`
    - On screen: the main image → a thumbnail strip underneath, replacing the dots.
    - States: 5+ images (4 shown + a half-visible 5th); exactly 4; 2 (left-aligned); thumbnail selected vs unselected (outline, or full vs dimmed opacity). Design both outline options for review.

### Make product video visible
- **Site:** At-home beauty ecommerce · PDP · All devices
- **FUQ:** Motivation · **Lever:** ↑ Motivation
- **Problem:** The video gallery autoplays for only a few seconds, so people read it as a GIF.
- **Arms:**
  - **T1 "Add a title"**: `PDP Video — Mobile/Desktop — T1 Title + Play`
    - On screen: a thin divider → a centred two-line title above the video gallery (line 1 bold caps "[RESULT] DONE AT HOME", line 2 smaller and muted "SEE IT ON REAL [USE]") → the gallery, with a play-icon overlay on video thumbnails only.
    - States: image tile (no icon) vs video tile (play icon).
  - **T2 "Add a thumbnail"**: `PDP Buy Box — Mobile/Desktop — T2 GIF Entry`
    - On screen: under the short-description bullets, above the variant selector: a small square GIF thumbnail with a play icon + an underlined "See it on real [use]" link. It opens the first video.
    - States: default / tapped (video modal open).
- **Design notes:** T2 doesn't touch the gallery itself, so leave the title and play icons out of T2.

## Social proof

### Move reviews higher + localised review headline
- **Site:** Mattress & furniture ecommerce · PDP · All devices
- **FUQ:** Trust · **Lever:** ↑ Motivation
- **Arms:**
  - **T1 "Reviews Higher"**: `PDP — Mobile/Desktop — T1 Reviews Higher`
    - On screen: buy box → the 2 blocks directly under it → **review module** (headline "See what other [locals] say", subline "Join [N]+ [local] customers", 5 reviews before "See more") → the feature blocks, each introduced by a small transition heading (product name + short subhead).
    - States: one frame per product type (copy differs per page); review with photo vs without.
- **Design notes:** On desktop the review section goes under the existing promo bar.

## Buy box & CTA

### Sticky ATC bar: one action, price inside the button
- **Site:** Art prints ecommerce · PDP · Mobile
- **FUQ:** — · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Sticky Bar"**: `PDP Sticky Bar — Mobile — T1 Single CTA`
    - On screen: a bottom sticky bar with a small "Preview" text link (left) + one wide primary button, left-aligned "Add to cart · $[price]". The two redirect links and "Need help? Chat with us" are removed.
    - States: short vs long price/currency; the longest size option still fits on one line.

### Reassurance strip below ATC (+ mirrored in the cart drawer)
- **Site:** At-home beauty ecommerce · PDP + cart drawer · All devices
- **FUQ:** Trust · **Lever:** ↓ Friction
- **Arms (each = a strip under ATC + a one-line version in the cart drawer header):**
  - **T1 "Purchase risk"**: `PDP ATC — All — T1 Returns`. Icon + "Change-of-mind returns" + "Return unused items within [N] days."
  - **T2 "Delivery clarity"**: `PDP ATC — All — T2 Delivery`. Icon + delivery-speed headline + one line. Make a domestic frame and an international frame.
  - **T3 "General"**: `PDP ATC — All — T3 Multi-signal`. A compact block: tagline + 2 bullet lines (shipping, returns) + "[rating] from [N] reviews".
- **Iteration arms (support signals):** **T1 "Chat support"** (chat icon + "Questions? Chat with us"); **T2 "Human support"** ("Real people, here to help after you buy"); **T3** a delivery line with no home-city mention.
- **Design notes:** Use the brand accent colour for icon strokes. The cart-drawer version is a single line with an icon.
