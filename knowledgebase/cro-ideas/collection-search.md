# Collection & Search Results Ideas

### Map vs list as the default view (mobile)
- **Site:** RV rental marketplace · Search results · Mobile
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Problem:** The results page defaults to the map only because that's how it was built.
- **Arms:**
  - **T1 "List by default"**: `Search Results — Mobile — T1 List Default`
    - On screen: the results list fills the screen on load. A pull handle at the top hints that the map is above.
    - States: list at rest / pulled down to reveal the map.
  - **T2 "Map + toggle"**: `Search Results — Mobile — T2 Map Toggle`
    - On screen: map default (as live) + one round white button at the top of the results area.
    - States: on the map it shows a list icon; on the list it shows a map icon.
- **Design notes:** Keep the toggle at the top, because at the bottom it covers listings. Desktop is split-screen and out of scope.

### Image carousel on mobile result cards
- **Site:** RV rental marketplace · Search results · Mobile
- **FUQ:** Motivation · **Lever:** ↑ Motivation
- **Arms:**
  - **T1 "Card carousel"** *(reconstructed)*: `Search Results — Mobile — T1 Card Images`. Each result card's image becomes a swipeable carousel with dots.
  - **T2 "Carousel + sticky filter"** *(reconstructed)*: `Search Results — Mobile — T2 Sticky Filter`. T1 plus a floating "Filters" pill that stays visible while scrolling.
  - States: card image 1 / mid-swipe; filter pill default / with an active-filter count.

### Sticky search prompt after browsing
- **Site:** Art & map prints ecommerce · Collection pages · Mobile
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Search popup"**: `Collection — Mobile — T1 Search Prompt`
    - On screen: after about two scrolls, a compact sticky card slides up from the bottom: "Looking for something specific?" + a search field (looks like an input, tapping it opens search) + a close ×.
    - States: hidden (top of page) / shown / closed (stays closed).
- **Design notes:** Keep it small. It's for people browsing without engaging, so it shouldn't feel like a pop-up.

### Sticky filter vs slide-out filter
- **Site:** Building-materials ecommerce · Collection · Desktop
- **FUQ:** — · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Sticky Filter"**: `Collection — Desktop — T1 Sticky Filter`. The filter/sort toolbar sticks under the header on scroll.
  - **T2 "Slide-out Filter"**: `Collection — Desktop — T2 Filter Drawer`. A "Filter" button opens a side drawer of filter groups with a sticky "View results" footer button.
  - States: toolbar at top / stuck; drawer closed / open / with selections.

### Top-of-collection trust banner
- **Site:** Building-materials ecommerce · Collection · All devices
- **FUQ:** Trust · **Lever:** ↑ Motivation
- **Arms (same content: "Trusted by [N]+", star rating, nationwide fast delivery):**
  - **T1 "Inline strip"** *(reconstructed)*: `Collection Banner — All — T1 Strip`. One slim row of 3 icon + text items.
  - **T2 "Card"** *(reconstructed)*: `Collection Banner — All — T2 Card`. A tinted card with a bold line for the rating and smaller lines below.
  - **T3 "Pill row"** *(reconstructed)*: `Collection Banner — All — T3 Pills`. 3 separate rounded pills.
  - States: mobile (stack or horizontal scroll) / desktop.

### Prominent sitewide search bar
- **Site:** Building-materials ecommerce; art prints ecommerce · Header · All devices
- **FUQ:** Understanding · **Lever:** ↓ Friction
- **Arms:**
  - **T1 "Visible search"** *(reconstructed)*: `Header — Desktop/Mobile — T1 Search Bar`. The icon becomes a full search field (placeholder "Search [products]…"). On mobile it's a second row under the logo.
  - States: empty / focused / typing with suggestions.
