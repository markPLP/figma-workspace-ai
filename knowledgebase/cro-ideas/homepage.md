# Homepage Ideas

### Hire-type / category selector that routes to search
- **Site:** RV rental marketplace · Homepage · All devices
- **FUQ:** Understanding, Motivation · **Lever:** ↓ Friction
- **Problem:** Visitors bounce before reaching search results. An earlier version pushed "How it works" too far down.
- **Idea:** Put clickable vehicle-type options high on the page. Each one opens search results already filtered to that type. Bring "How it works" up.
- **Arms:**
  - **T1 "Motivation + Type Icons"**: `Homepage — Mobile — T1 Motivation + Icons` (+ Desktop)
    - On screen: hero → a "Find your perfect [vehicle]" motivation image slider (4–6 lifestyle photos, short caption each) → a row of vehicle-type icon tiles (icon + label) → "How it works" (3 steps, with copy tweaks) → a static closing "Included in every hire" section.
    - States: slider at rest / mid-swipe with a peek of the next card; type tile default / pressed. On desktop the slider is a static row with no swipe.
  - **T2 "Type Photo Slider"**: `Homepage — Mobile — T2 Type Photos`
    - On screen: hero → 3 large photo toggles (e.g. Caravan / Campervan / Motorhome), each with a photo and label → "How it works". The redundant "endless options" section is removed.
    - States: toggle unselected / selected.
  - **T3 "Type Icons"**: `Homepage — Mobile — T3 Type Icons`
    - On screen: hero → type icon tiles → "How it works". Keeps the "included in every hire" and "endless options" sections.
- **Design notes:** Only the type tiles are clickable. Slider captions and section titles aren't. Give "How it works" its own "Search [vehicles]" CTA.

### Declutter the hero + live trust figures + product tiles
- **Site:** Home-energy quote comparison · Homepage · All devices (layouts differ)
- **FUQ:** Trust, Understanding · **Lever:** ↓ Friction
- **Problem:** Repeated copy pushes the postcode field down. Trust figures sit several scrolls below. Visitors think the site is solar-only.
- **Idea:** Cut the repeated copy so the quote box moves up, and move live trust stats into the hero.
- **Arms (ladder):**
  - **T2 "No Product Tiles"**: `Homepage Hero — Desktop/Mobile — T2 Declutter`
    - On screen: H1 (as live) → one short subhead → a condensed quote box (postcode input + "Get quotes" button) → a trust strip right under it (e.g. "[N] reviews · [rating]★ · [N] installers vetted"). The repeated paragraph is removed.
    - States: postcode empty / filled / error.
  - **T1 "Product Selector"**: `Homepage Hero — Desktop/Mobile — T1 Product Tiles`
    - On screen: T2, plus a row of 4–5 tappable product tiles above the postcode box (Solar · Battery · EV charger · Heat pump · Other). Each tile has an icon and a label.
    - States: no tile selected / one selected (single-select highlight). The postcode box is unchanged.
- **Design notes:** Tiles change only their visual state. The form still submits the same way. On mobile, tiles go in a 2- or 3-column grid; on desktop, one row.

### "Start here" guides pointing to pillar pages
- **Site:** Home-energy quote comparison · Homepage · All devices
- **FUQ:** Understanding · **Lever:** ↑ Motivation
- **Idea:** Point the "101 / start here" tiles at in-depth guide pages and rename the heading.
- **Arms:**
  - **T1 "Guides"**: `Homepage 101 Section — All — T1 Guides`
    - On screen: the same tile grid (icon, title, description, button). Heading becomes "[Topic] Guides: Start Here". Only the links change.
    - States: none new. One frame, annotated with the new links.
- **Design notes:** A non-inferiority test, so the design should barely change.

### Reinstate a section removed in a redesign (isolation test)
- **Site:** Home-energy quote comparison · Homepage · Desktop
- **Idea:** Put the founder-video/media section back on top of the redesign that removed it.
- **Arms:**
  - **T1 "Media section"**: `Homepage — Desktop — T1 Media Back`
    - On screen: the redesigned homepage (baseline) + the media section (video thumbnail with play button, short intro copy) back in its original slot.
    - States: video poster / playing.
- **Design notes:** The Control frame is the redesign, not the original. Mark the duplicate-video failure state as "must not happen".

### Inline postcode entry instead of CTA buttons
- **Site:** Home-energy quote comparison · Homepage · All devices
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Inline input, overlay button"** *(reconstructed)*: `Homepage CTA — All — T1 Inline Postcode`. Each callout becomes a postcode input + the existing "Get quotes" button.
  - **T2 "Inline input, own button"** *(reconstructed)*: `Homepage CTA — All — T2 Inline Postcode Own Btn`. The same, but with a new button style built for the input pair.
  - States for both: empty / typing / invalid postcode / submitting.

### Long-form sales-letter rewrite with video alongside
- **Site:** Home-energy quote comparison · Homepage · All devices
- **FUQ:** Motivation, Trust · **Lever:** ↑ Motivation
- **Arms:**
  - **T1 "Copy rewrite"** *(reconstructed)*: `Homepage Top — All — T1 Copy`. A new sales-letter copy block in the current layout.
  - **T2 / T3 "Copy + video column"** *(reconstructed)*: `Homepage Top — Desktop — T2/T3 Two Column`. Two different rewrites, each in a two-column layout: copy on the left, founder video on the right. On mobile they stack, with the video after the first paragraph.

### Starter-kit chooser: 3 cards with decision labels
- **Site:** At-home beauty ecommerce · Homepage + selected PDPs · All devices
- **FUQ:** Difference, Understanding · **Lever:** ↓ Friction
- **Problem:** Too many similar kits with no clear difference, so the kit section got little engagement.
- **Arms:**
  - **T1 "Homepage"**: `Homepage Kits — Mobile/Desktop — T1 3 Cards`
    - On screen: headline ("Easy, [result] at home") + subtitle ("Not sure where to start? …") → 3 kit cards. Each card: product image, 2 label chips (e.g. "Easiest" · "2 weeks wear"), a 2-line description, and a "See kit" CTA.
    - States: mobile slider with a peek of the 3rd card; desktop row of 3; card hover.
  - **T2 "Selective PDP"**: `PDP Kits — Mobile — T2 3 Cards`. The same chooser placed on related PDPs, with the current product's card marked "You're viewing".

### Review widget + "every booking includes" message bar
- **Site:** RV rental marketplace · Homepage / landing · Mobile
- **FUQ:** Trust, Understanding · **Lever:** ↑ Motivation
- **Arms:**
  - **T1 "Review widget"** *(reconstructed)*: `Homepage — Mobile — T1 Reviews`. A review-score widget (stars, score, review count, platform logo) under the hero.
  - **T2 "Reviews + message bar"** *(reconstructed)*: `Homepage — Mobile — T2 Reviews + Includes`. T1 plus a thin bar ("Every hire includes: insurance · roadside assist · 24/7 support") with small icons.

### Homepage category browse + value messaging
- **Site:** Art & map prints ecommerce · Homepage · All devices
- **FUQ:** Understanding, Difference · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Categories + value"** *(reconstructed)*: `Homepage — All — T1 Categories`. Hero → a category tile grid (image + label) → a value-prop strip (3–4 icon + short line items) → featured products. Search stays in the header and isn't made more prominent.
