# Personal Finance Tracker — Brief

## Basics
- **Project slug:** finance-tracker
- **Client / purpose:** Personal / portfolio. A B2C web app for tracking personal money.
- **Product type:** Responsive web app
- **Viewports:** mobile 390×844 and desktop 1440×900
- **Modes:** dark only
- **Design system:** `finance` → `ds-finance-*` skills
- **Figma file (output):** https://www.figma.com/design/0h0Dzw4UwH7F3bYimZE5iy/Untitled (Page 1, empty as of 2026-10-27)
- **Figma DS file:** none. The DS lives in the skills for now.
- **Workflow:** free-plan (see `knowledgebase/free-plan-workflow.md`). HTML drafts first; import or rebuild decided after review.

## Users & goal
- **Primary user:** An individual, 25–40, managing their own spending across a couple of accounts.
- **Their main job on this product:** See where their money went this month and whether they're on budget.
- **What success looks like:** In under 5 seconds on the dashboard: balance, this month's in vs out, and which budget is in trouble.

## Screens
Items marked *(decided by Claude)* were filled in because the request didn't say. Change any of them.

| Screen | Purpose | Key content (be specific) | Status |
|---|---|---|---|
| Dashboard | Overview at a glance | Total balance (Display/Amount) + change vs last month; 3 stat cards: Income, Spending, Savings rate; line chart of balance over 30 days with a Week/Month/Year switch; "Budgets needing attention" (top 3 budget rows); 5 most recent transactions + "View all" *(decided by Claude)* | drafted |
| Transactions | Find and review every transaction | Search; filter chips (All, Income, Expenses, + category); month switch; list grouped by day with a daily total; each row: category icon, merchant, category · account, amount. Desktop: table-like columns (Merchant, Category, Account, Date, Amount) + summary card (In / Out / Net for the period) *(decided by Claude)* | drafted |
| Budget | Plan and track spending limits | Month switch; summary: total budget, spent, left, with an overall progress bar; donut of spending by category; budget rows for 5 categories (Groceries, Dining out, Transport, Shopping, Entertainment) with statuses: on track, near limit, over; "+ New budget" button *(decided by Claude)* | drafted |

## Decisions already made
- Dark navy surfaces, white text, green for positive values, red for negative.
- Ordinary expenses are white with a "−" sign. Red is kept for things that need attention (over budget, losses), so the screen isn't a wall of red.
- Mobile: bottom tab bar (Home, Transactions, Budget, Profile). Desktop: left sidebar.
- Line chart for balance (trend over time matters more than comparing periods).

## Constraints / don'ts
- Every container auto-layout ready (flex rows and columns only); all layers clearly named.
- WCAG AA text contrast (checked in `ds-finance-variables`). Sign never shown by colour alone.
- No invented values: only DS tokens and styles.

## References
None yet. `refs/refs.md` is empty. Optional: add 2–3 screenshots and run `/research-refs`.
