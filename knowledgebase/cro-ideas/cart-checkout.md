# Cart, Cart Drawer & Checkout Ideas

### Mobile cart clean-up: products first
- **Site:** Supplements ecommerce · Cart page · Mobile
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Problem:** The mobile cart opens with a loyalty-points sign-in and the main CTA is unclear. Product cards are busy, quantity needs manual typing, and the free-shipping threshold takes over the screen.
- **Arms:**
  - **T1 "UX Clean Up"**: `Cart — Mobile — T1 Clean Up`
    - On screen: "Your Cart ([N] items)" → product cards (image, name, "60 capsules · one-time purchase", unit price, line total, delete icon, ± stepper) → "Have a discount code? Add it here" (collapsed) → a tighter upsell row (smaller type) → a one-line free-shipping message → **sticky footer** (Subtotal, Order total, "Proceed to checkout", "[N]% of orders arrive in 2–5 days").
    - States: 1 item vs 3; discount collapsed / open / applied (total updates); shipping threshold not met ("$[X] away from free shipping") / met (confirmation).
  - **T2 "Reorder only"**: `Cart — Mobile — T2 Reorder`. The same order, heading, sticky footer, shipping line and discount collapse, but the product cards and upsell keep the live design.
- **Design notes:** Remove loyalty-point messages from both arms.

### Delivery-cost certainty in the cart page
- **Site:** Building-materials ecommerce · Cart page · All devices
- **FUQ:** Urgency, Trust · **Lever:** ↑ Motivation (AOV)
- **Shared components:** **Delivery bar**: message + progress track with milestone markers ("Spend £[X] more for half-price delivery" → "You've unlocked half-price delivery, £[Y] more for free" → "Free delivery unlocked"). **Estimated delivery box**: truck icon + "Estimated delivery: [date]–[date]" + a short note.
- **Arms:**
  - **T1 "Estimated delivery"**: `Cart — Mobile/Desktop — T1 Est Delivery`. The delivery box directly below "Go to checkout".
  - **T2 "Free delivery bar"**: `Cart — Mobile/Desktop — T2 Delivery Bar`. The bar below the "My cart" title on mobile, or at the top of the right sidebar on desktop.
  - **T3 "Combined"**: `Cart — Mobile/Desktop — T3 Combined`. Both.
  - States: bar at initial / half / free; a basket with no eligible products (bar hidden); each market's language and currency version.
- **Design notes:** The cart's real job is "do I have the right parts in the right quantities?", so keep the line items easy to scan.

### Delivery bar + "You might also need" in the cart drawer
- **Site:** Building-materials ecommerce · Cart drawer · All devices
- **Arms:**
  - **T1 "Delivery bar"**: `Cart Drawer — Mobile/Desktop — T1 Delivery Bar`. The delivery bar under the drawer header. It's information only, not clickable.
  - **T2 "Bar + also need"**: `Cart Drawer — Mobile/Desktop — T2 Also Need`. T1 plus a "You might also need…" row of 2–4 small product cards above the totals (only when the drawer opens from a PDP).
  - States: initial / half / free; drawer with 1 item vs many (scroll).

### Cart social proof + mobile sticky checkout + "save this quote"
- **Site:** Building-materials ecommerce · Cart page · All devices
- **FUQ:** Trust · **Lever:** ↑ Motivation
- **Arms (ladder):**
  - **T1 "Review + Sticky"**: `Cart — Mobile/Desktop — T1 Reviews`
    - On screen: a reviews block (3 cards: stars, quote, first name, no dates). Desktop = 3 static cards with no arrows. Mobile = a slider with arrows. Plus, on mobile only, a sticky "Go to checkout" bar (total + button).
    - States: mobile slider card 1 / 2 / 3; sticky bar visible.
  - **T2 "Save Quote + Sticky"**: `Cart — Mobile/Desktop — T2 Save Quote`. T1 plus a low-key outlined "Log in to save this quote" button (60–70% width) under the secure-payments message.
    - States: logged out (our button) / logged in (the existing "Save my quote" link styled as a bordered button).
- **Design notes:** Each language has its own set of reviews, not machine translation.

### Checkout trust bundle (final step)
- **Site:** Parking-space rental marketplace · Checkout / reserve page · Mobile-first
- **FUQ:** Trust, Understanding · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Trust bundle"**: `Checkout — Mobile/Desktop — T1 Trust`
    - On screen, in the booking summary card: "Deposits" + an info icon (tooltip) → a stacked card (Monthly recurring $[X] "Starts [date]", Deposit $[Y], divider, "You're only charged once the host confirms…") → guarantee + 24/7 support rows (custom icons) → "What happens after you reserve:" 3 numbered steps → "Trusted by [N]+ [customers] since [year]" + 4 icon signals. In the left column: the header becomes "Reserve now", plus payment microcopy "Your card details are secured and never stored."
    - States: tooltip closed / open; logged out (sign-up form shown) / logged in (payment form active).
- **Design notes:** Use custom icons, never emoji, and say each claim once only.
