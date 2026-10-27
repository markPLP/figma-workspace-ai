# Marketplace Listing & Booking Flow Ideas

### "Included in your booking cost" next to the price
- **Site:** RV rental marketplace · Listing page · Mobile
- **FUQ:** Understanding, Trust · **Lever:** ↑ Motivation
- **Problem:** Visitors see a price without knowing what it covers.
- **Shared component:** a green bar: shield icon + "Included in your booking cost" + "see more" + chevron. It expands to 4 trust rows (icon + one line each: insurance, roadside assist, 24/7 support, secure payment).
- **Arms:**
  - **T1 "Listing visible"**: `Listing Sticky Bar — Mobile — T1 Inclusions`. The bar sits on top of the bottom sticky CTA bar (price + Continue) and moves with it.
  - **T2 "Inclusions closed low"**: `Booking Widget — Mobile — T2 Inclusions`. The bar sits inside the opened booking widget, directly below the total price, collapsed.
  - **T3 "Static block"** *(reconstructed)*: `Listing — Mobile — T3 Inclusions Block`. Always open, after the "important stuff" card.
  - **T4 "Accordion before card"** *(reconstructed)*: `Listing — Mobile — T4 Inclusions Accordion`. Collapsible, before that card.
  - States (all): collapsed / expanded; with the chat bubble present (no overlap).
- **Design notes:** It closes when the visitor scrolls. Each test uses one placement only.

### Sticky date selector + price read-back
- **Site:** RV rental marketplace · Listing page · Mobile
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Problem:** The page never shows which dates the price is for, or asks the visitor to choose dates.
- **Arms (T2 contains T1):**
  - **T1 "Sticky price/date selector"**: `Listing Sticky Bar — Mobile — T1 Date Selector`
    - On screen: the sticky bar's left side shows "From $[X]/day" or the chosen dates; the right side is the CTA. Tapping opens a **bottom sheet**: handle, title "Select dates", calendar, a price row, "Clear dates", "Continue".
    - States: bar with no dates ("Select dates" CTA); bar with dates ("12–18 Mar · $[total] for [N] days" + "Edit"); sheet empty; sheet mid-pick (start chosen); sheet range picked (live total); sheet unavailable dates.
  - **T2 "Sticky + page selector"**: `Listing — Mobile — T2 Date Module`
    - On screen: T1, plus an in-page module under the description: "Your dates" field + total + "Edit dates". The old availability section is hidden.
    - States: no dates / dates chosen.

### Simplify the final booking review step
- **Site:** RV rental marketplace · Booking flow final step · All devices
- **FUQ:** Understanding, Trust · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "UX simplify"**: `Booking Review — Mobile/Desktop — T1 Simplify`
    - On screen, in order: page title (unchanged) → **Trip details** card (dates, vehicle type, excess, guests, licence country as short label/value rows, plus a cancellation-policy dropdown) → **Extras** → reply-to-owner (as live) with the **message owner** option highlighted → **Price** section → Request CTA.
    - States: request-to-book ("No payment until [owner] accepts" under the CTA) vs instant booking (no such line, CTA "Go to payment"); cancellation dropdown open.
  - **T2 "Simplify + inclusions"**: `Booking Review — Mobile/Desktop — T2 Inclusions`. T1, plus a static, non-clickable inclusions bar directly below the price table.
- **Design notes:** Keep the inclusions copy identical to what's live, and keep T2 tight so the page doesn't get long. Design for a 3-step flow and a 4-step flow.

### Sticky in-page anchor bar on long listings
- **Site:** RV rental marketplace · Listing page · All devices
- **Arms:**
  - **T1 "Jump links"** *(reconstructed)*: `Listing — Desktop/Mobile — T1 Anchor Bar`. A sticky row of text tabs (Amenities · Photos · Hiring rules · About), with the active tab underlined as you scroll.
  - States: at top (not stuck) / stuck / each tab active.

### "Important stuff" card redesign
- **Site:** RV rental marketplace · Listing page · All devices
- **Arms:**
  - **T1 "Scannable card"** *(reconstructed)*: `Listing Important Stuff — All — T1 Redesign`. An icon + short label + value row for each rule (pets, smoking, minimum age, kms), with "See all rules" expanding the full text.
  - States: collapsed / expanded.

### Feature badges / pills on the listing summary
- **Site:** RV rental marketplace · Listing page · All devices
- **Arms:**
  - **T1 "Feature pills"** *(reconstructed)*: `Listing Summary — All — T1 Pills`. Pills for key options (e.g. "Delivery available", "Tow-ready") in the summary badge row.
  - **T2 "Pills + cost accordion"** *(reconstructed)*: `Listing — All — T2 Pills + Costs`. T1 plus a collapsible booking-cost breakdown before the "important stuff" card.
  - States: listing with 0 / 1 / 3 special pills.

### Booking widget changes
- **Site:** RV rental marketplace · Listing page · All devices
- **Arms:**
  - **T1 "Clearer breakdown"** *(reconstructed)*: `Booking Widget — All — T1 Breakdown`. Line items (nightly × nights, fees, total) with a bold total and the CTA right under it.
  - **T2 "CTA reword"** *(reconstructed)*: `Booking Widget — All — T2 CTA Copy`. T1 plus CTA text that names the next step (e.g. "Request to book, no charge yet").
