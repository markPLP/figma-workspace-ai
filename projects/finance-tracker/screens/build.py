"""Builds the six finance-tracker HTML drafts (self-contained files) from shared parts."""
import sys, pathlib, re

OUT = pathlib.Path(sys.argv[1])

CSS = """
:root {
  --surface-page:#0B1426; --surface-sunken:#08101F; --surface-card:#111D35; --surface-raised:#18264A;
  --surface-accent:#34D399; --surface-positive-subtle:#10302B; --surface-negative-subtle:#3A1B26;
  --text-primary:#FFFFFF; --text-secondary:#A9B4CC; --text-tertiary:#8090B0;
  --text-positive:#34D399; --text-negative:#F87171; --text-on-accent:#06231A;
  --border-subtle:#1F2D4D; --border-default:#2A3A5E; --border-strong:#5B6C94; --border-focus:#34D399;
  --chart-1:#60A5FA; --chart-2:#A78BFA; --chart-3:#FBBF24; --chart-4:#2DD4BF; --chart-5:#F472B6;
  --space-1:4px; --space-2:8px; --space-3:12px; --space-4:16px; --space-5:20px; --space-6:24px;
  --space-8:32px; --space-10:40px; --space-12:48px;
  --radius-sm:8px; --radius-md:12px; --radius-lg:16px; --radius-full:999px;
}
* { box-sizing:border-box; margin:0; padding:0; }
/* Canvas around the frame is preview chrome, not part of the design. */
body { background:var(--surface-sunken); display:flex; justify-content:center; padding:var(--space-10) 0;
       font-family:Inter, system-ui, sans-serif; font-variant-numeric:tabular-nums; color:var(--text-primary); }
button { font:inherit; color:inherit; border:0; background:none; cursor:pointer; }
svg.i { width:20px; height:20px; flex:none; fill:none; stroke:currentColor; stroke-width:1.8;
        stroke-linecap:round; stroke-linejoin:round; }
svg.i.s16 { width:16px; height:16px; }
svg.i.s24 { width:24px; height:24px; }

/* Type styles (desktop values; mobile overrides below) */
.t-display-amount { font-size:40px; line-height:48px; font-weight:600; letter-spacing:-0.02em; }
.t-heading-h1 { font-size:28px; line-height:36px; font-weight:600; letter-spacing:-0.01em; }
.t-heading-h2 { font-size:20px; line-height:28px; font-weight:600; letter-spacing:-0.01em; }
.t-heading-h3 { font-size:16px; line-height:24px; font-weight:600; }
.t-body-large { font-size:16px; line-height:24px; font-weight:400; }
.t-body-default { font-size:14px; line-height:20px; font-weight:400; }
.t-body-small { font-size:12px; line-height:16px; font-weight:400; }
.t-label-default { font-size:14px; line-height:20px; font-weight:500; }
.t-label-small { font-size:12px; line-height:16px; font-weight:500; letter-spacing:0.02em; }
.mobile .t-display-amount { font-size:32px; line-height:40px; }
.mobile .t-heading-h1 { font-size:24px; line-height:32px; }
.mobile .t-heading-h2 { font-size:18px; line-height:26px; }
.c-secondary { color:var(--text-secondary); } .c-tertiary { color:var(--text-tertiary); }
.c-positive { color:var(--text-positive); } .c-negative { color:var(--text-negative); }

/* Auto-layout primitives: every container is a row or a column */
.col { display:flex; flex-direction:column; }
.row { display:flex; flex-direction:row; align-items:center; }
.fill { flex:1 1 0; min-width:0; }
.hug { flex:none; }
.between { justify-content:space-between; }
.top { align-items:flex-start; } .stretch { align-items:stretch; }
.g1{gap:var(--space-1)} .g2{gap:var(--space-2)} .g3{gap:var(--space-3)} .g4{gap:var(--space-4)}
.g5{gap:var(--space-5)} .g6{gap:var(--space-6)} .g8{gap:var(--space-8)}
.r { text-align:right; }

/* Frames */
.frame { background:var(--surface-page); overflow:hidden; flex:none; }
.frame.mobile { width:390px; height:844px; display:flex; flex-direction:column; }
.frame.desktop { width:1440px; min-height:900px; display:flex; flex-direction:row; align-items:stretch; }

/* Status Bar (DS GAP) */
.status-bar { height:44px; padding:0 var(--space-6); justify-content:space-between; flex:none; }
.status-icons { gap:var(--space-1); }
.status-icons i { display:block; width:16px; height:10px; border-radius:2px; background:var(--text-primary); }

/* Top Bar */
.topbar-m { height:56px; padding:0 var(--space-4); gap:var(--space-3); flex:none; }
.topbar-d { gap:var(--space-4); }

/* Mobile scroll area */
.scroll { flex:1 1 0; overflow-y:auto; padding:var(--space-2) var(--space-4) var(--space-6); display:flex;
          flex-direction:column; gap:var(--space-4); scrollbar-width:none; }
.scroll::-webkit-scrollbar { display:none; }
.scroll > * { flex:none; }
.hscroll { overflow-x:auto; scrollbar-width:none; margin:0 calc(-1 * var(--space-4)); padding:0 var(--space-4); }
.hscroll::-webkit-scrollbar { display:none; }

/* Tab Bar */
.tabbar { height:72px; padding:var(--space-2) var(--space-2) var(--space-4); background:var(--surface-sunken);
          border-top:1px solid var(--border-subtle); flex:none; align-items:stretch; }
.tab { flex:1 1 0; gap:var(--space-1); align-items:center; justify-content:center; color:var(--text-secondary); }
.tab.active { color:var(--text-positive); }

/* Sidebar */
.sidebar { width:240px; flex:none; background:var(--surface-sunken); padding:var(--space-6) var(--space-4);
           gap:var(--space-8); border-right:1px solid var(--border-subtle); }
.logo { gap:var(--space-3); padding:0 var(--space-3); }
.logo-mark { width:32px; height:32px; border-radius:var(--radius-sm); background:var(--surface-accent);
             color:var(--text-on-accent); justify-content:center; }
.nav-item { height:40px; padding:0 var(--space-3); gap:var(--space-3); border-radius:var(--radius-sm);
            color:var(--text-secondary); }
.nav-item.active { background:var(--surface-raised); color:var(--text-primary); }
.nav-item.active svg { color:var(--text-positive); }
.user-block { gap:var(--space-3); padding:var(--space-3); border-top:1px solid var(--border-subtle); margin-top:auto; }

/* Desktop main column */
.main { flex:1 1 0; min-width:0; padding:var(--space-8); gap:var(--space-6); }

/* Buttons */
.btn { height:40px; padding:0 var(--space-4); border-radius:var(--radius-md); gap:var(--space-2);
       font-size:14px; line-height:20px; font-weight:500; flex:none; display:flex; align-items:center; }
.btn.sm { height:32px; padding:0 var(--space-3); border-radius:var(--radius-sm); font-size:12px; line-height:16px; }
.btn.primary { background:var(--surface-accent); color:var(--text-on-accent); }
.btn.secondary { background:var(--surface-raised); color:var(--text-primary); border:1px solid var(--border-default); }
.btn.ghost { color:var(--text-secondary); }
.btn.only { width:40px; padding:0; justify-content:center; }
.btn.only.sm { width:32px; }

/* Inputs & selection */
.input { height:40px; padding:0 var(--space-3); gap:var(--space-2); background:var(--surface-raised);
         border:1px solid var(--border-strong); border-radius:var(--radius-sm); color:var(--text-secondary); }
.input span { color:var(--text-tertiary); }
.chip { height:32px; padding:0 var(--space-3); border-radius:var(--radius-full); border:1px solid var(--border-default);
        color:var(--text-secondary); flex:none; white-space:nowrap; }
.chip.on { background:var(--surface-raised); border-color:var(--border-strong); color:var(--text-primary); }
.seg { background:var(--surface-sunken); padding:var(--space-1); border-radius:var(--radius-sm); gap:var(--space-1); flex:none; }
.seg span { height:32px; padding:0 var(--space-3); display:flex; align-items:center; border-radius:6px; color:var(--text-secondary); }
.seg span.on { background:var(--surface-raised); color:var(--text-primary); }

/* Cards */
.card { background:var(--surface-card); border:1px solid var(--border-subtle); border-radius:var(--radius-lg);
        padding:var(--space-6); gap:var(--space-4); display:flex; flex-direction:column; }
.mobile .card { padding:var(--space-5); }
.card.flush, .mobile .card.flush { padding:0; gap:0; overflow:hidden; }
.card-head { gap:var(--space-3); }
.flush > .card-head { padding:var(--space-5) var(--space-6) var(--space-2); }
.mobile .flush > .card-head { padding:var(--space-4) var(--space-5) var(--space-2); }
.stat { min-width:0; gap:var(--space-2); }
.hscroll .stat { width:168px; flex:none; }

.badge { height:24px; padding:0 var(--space-2); border-radius:var(--radius-full); gap:var(--space-1); flex:none; }
.badge.pos { background:var(--surface-positive-subtle); color:var(--text-positive); }
.badge.neg { background:var(--surface-negative-subtle); color:var(--text-negative); }

.cat { width:40px; height:40px; border-radius:var(--radius-md); background:var(--surface-raised);
       justify-content:center; flex:none; color:var(--text-primary); }
.cat.sm { width:32px; height:32px; }
.cat.income { background:var(--surface-positive-subtle); color:var(--text-positive); }

.txn { padding:var(--space-3) var(--space-4); gap:var(--space-3); border-bottom:1px solid var(--border-subtle); }
.desktop .txn { padding:var(--space-3) var(--space-6); }
.txn:last-child { border-bottom:0; }
.txn .amt { flex:none; text-align:right; }
.col-cat { width:180px; flex:none; } .col-acct { width:180px; flex:none; }
.col-date { width:140px; flex:none; } .col-amt { width:140px; flex:none; text-align:right; justify-content:flex-end; }
.thead { padding:var(--space-3) var(--space-6); gap:var(--space-3); border-bottom:1px solid var(--border-subtle);
         background:var(--surface-sunken); color:var(--text-tertiary); }
.day-head { padding:var(--space-4) var(--space-6) var(--space-2); gap:var(--space-3); color:var(--text-secondary);
            border-bottom:1px solid var(--border-subtle); }
.mobile .day-head { padding:var(--space-2) var(--space-1); border:0; }

.bar { height:8px; border-radius:var(--radius-full); background:var(--surface-raised); overflow:hidden; width:100%; }
.bar > i { display:block; height:100%; border-radius:var(--radius-full); }
.budget-row { gap:var(--space-2); }
.list-row { padding:var(--space-4) var(--space-6); border-bottom:1px solid var(--border-subtle); }
.mobile .list-row { padding:var(--space-4) var(--space-5); }
.list-row:last-child { border-bottom:0; }

.avatar { width:40px; height:40px; border-radius:var(--radius-full); background:var(--surface-raised);
          justify-content:center; flex:none; }
.avatar.s32 { width:32px; height:32px; }
.dot { width:8px; height:8px; border-radius:var(--radius-full); flex:none; }
.chart svg { display:block; width:100%; }
"""

ICONS = {
    "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
    "pie": '<path d="M21 12a9 9 0 1 1-9-9v9z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15z"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5"/><path d="M5 20h14"/>',
    "chev-l": '<path d="m15 6-6 6 6 6"/>',
    "chev-r": '<path d="m9 6 6 6-6 6"/>',
    "wallet": '<path d="M4 7h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4z"/><path d="M4 7V6a2 2 0 0 1 2-2h10"/><circle cx="16" cy="13.5" r="1"/>',
    "Groceries": '<path d="M6 6h15l-1.5 9h-12z"/><circle cx="9" cy="20" r="1"/><circle cx="18" cy="20" r="1"/><path d="M6 6 5 3H2"/>',
    "Dining": '<path d="M7 3v8a2 2 0 0 0 2 2v8M11 3v8M7 3v4M17 3c-2 2-2 6 0 8v10"/>',
    "Transport": '<path d="M5 16V9l2-4h10l2 4v7"/><path d="M3 16h18v3H3z"/><circle cx="7.5" cy="12.5" r="1"/><circle cx="16.5" cy="12.5" r="1"/>',
    "Shopping": '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    "Entertainment": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9 5 3-5 3z"/>',
    "Health": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "Income": '<path d="M12 19V5M5 12l7-7 7 7"/>',
}


def _scale_path(d, k):
    out, i = [], 0
    for cmd, args in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
        nums = [float(n) for n in re.findall(r"-?\d*\.?\d+", args)]
        if cmd in "Aa":
            scaled = [n if j % 7 in (2, 3, 4) else n * k for j, n in enumerate(nums)]
        else:
            scaled = [n * k for n in nums]
        out.append(cmd + " ".join(f"{n:.3f}".rstrip("0").rstrip(".") for n in scaled))
    return "".join(out)


def _scale_markup(markup, k):
    markup = re.sub(r'd="([^"]*)"', lambda m: f'd="{_scale_path(m.group(1), k)}"', markup)
    return re.sub(r'(?<=[\s])(cx|cy|r|x|y|width|height|rx)="([\d.]+)"',
                  lambda m: f'{m.group(1)}="{float(m.group(2)) * k:g}"', markup)


def ic(name, cls=""):
    # The Figma importer ignores viewBox scaling, so geometry is drawn at the final pixel size.
    size = 16 if "s16" in cls else 24 if "s24" in cls else 20
    k = size / 24
    body = _scale_markup(ICONS[name], k)
    return (f'<svg class="i {cls}" width="{size}" height="{size}" viewBox="0 0 {size} {size}" '
            f'style="stroke-width:{1.8 * k:g}" aria-hidden="true">{body}</svg>')


# ---------- data (one source so every screen agrees) ----------
DAYS = [
    ("Today · Oct 27", "−$114.64", False, [
        ("Whole Foods Market", "Groceries", "Chase Checking", "Oct 27, 9:41 AM", "−$84.20", "exp"),
        ("Uber", "Transport", "Amex Gold", "Oct 27, 8:12 AM", "−$18.45", "exp"),
        ("Spotify", "Entertainment", "Amex Gold", "Oct 27, 6:00 AM", "−$11.99", "exp"),
    ]),
    ("Yesterday · Oct 26", "+$2,951.70", True, [
        ("Acme Corp Payroll", "Income", "Chase Checking", "Oct 26", "+$3,210.00", "inc"),
        ("Nobu Downtown", "Dining", "Amex Gold", "Oct 26", "−$212.00", "alert"),
        ("Shell", "Transport", "Chase Checking", "Oct 26", "−$46.30", "exp"),
    ]),
    ("Saturday · Oct 24", "−$152.75", False, [
        ("Zara", "Shopping", "Amex Gold", "Oct 24", "−$129.00", "exp"),
        ("Trader Joe's", "Groceries", "Chase Checking", "Oct 24", "−$63.75", "exp"),
        ("Venmo from Alex Kim", "Income", "Chase Checking", "Oct 24", "+$40.00", "inc"),
    ]),
    ("Friday · Oct 23", "−$29.68", False, [
        ("Blue Bottle Coffee", "Dining", "Amex Gold", "Oct 23", "−$6.50", "exp"),
        ("CVS Pharmacy", "Health", "Chase Checking", "Oct 23", "−$23.18", "exp"),
    ]),
]
RECENT = [t for _, _, _, ts in DAYS for t in ts][:5]

# name, spent, limit, chart var, status
BUDGETS = [
    ("Groceries", 412, 600, "--chart-1", "On Track"),
    ("Dining", 486, 400, "--chart-2", "Over"),
    ("Transport", 228, 250, "--chart-3", "Near Limit"),
    ("Shopping", 310, 450, "--chart-4", "On Track"),
    ("Entertainment", 96, 200, "--chart-5", "On Track"),
]
BUDGET_LABEL = {"Dining": "Dining out"}


# ---------- components ----------
def amount(value, kind):
    sign = "Income" if kind == "inc" else "Expense"
    emph = "Alert" if kind == "alert" else "Default"
    cls = {"inc": "c-positive", "alert": "c-negative", "exp": ""}[kind]
    return (f'<span class="t-label-default amt {cls}" data-ds="Amount" data-name="Amount" '
            f'data-variant="Sign={sign}, Emphasis={emph}">{value}</span>')


def cat_icon(cat, small=False):
    cls = "cat row" + (" sm" if small else "") + (" income" if cat == "Income" else "")
    return (f'<div class="{cls}" data-ds="Category Icon" data-name="Category Icon / {cat}" '
            f'data-variant="Category={cat}">{ic(cat, "s16" if small else "")}</div>')


def txn_row(t, viewport):
    merchant, cat, acct, date, value, kind = t
    meta = f"{cat} · {acct}" + (" · Over budget" if kind == "alert" else "")
    if viewport == "Mobile":
        return f'''<div class="txn row" data-ds="Transaction Row" data-name="Transaction Row / {merchant}" data-variant="State=Default, Viewport=Mobile">
  {cat_icon(cat)}
  <div class="col fill" data-name="Text" data-sizing="fill"><span class="t-body-default">{merchant}</span><span class="t-body-small c-tertiary">{meta}</span></div>
  {amount(value, kind)}
</div>'''
    flag = ' · <span class="c-negative">Over budget</span>' if kind == "alert" else ""
    return f'''<div class="txn row" data-ds="Transaction Row" data-name="Transaction Row / {merchant}" data-variant="State=Default, Viewport=Desktop">
  <div class="row g3 fill" data-name="Merchant" data-sizing="fill">{cat_icon(cat)}<span class="t-body-default">{merchant}</span></div>
  <span class="t-body-default c-secondary col-cat" data-name="Category">{cat}{flag}</span>
  <span class="t-body-default c-secondary col-acct" data-name="Account">{acct}</span>
  <span class="t-body-small c-tertiary col-date" data-name="Date">{date}</span>
  <div class="row col-amt" data-name="Amount Cell">{amount(value, kind)}</div>
</div>'''


def budget_row(b, small=False, show_icon=True):
    name, spent, limit, color, status = b
    label = BUDGET_LABEL.get(name, name)
    pct = min(100, round(spent / limit * 100))
    fill = "--text-negative" if status == "Over" else ("--chart-3" if status == "Near Limit" else color)
    left = limit - spent
    note = (f'<span class="t-body-small c-negative">${-left} over</span>' if left < 0
            else f'<span class="t-body-small c-secondary">${left} left</span>')
    pct_label = f'<span class="t-body-small c-tertiary">{round(spent / limit * 100)}%</span>'
    icon = cat_icon(name, small) if show_icon else ""
    return f'''<div class="col budget-row" data-ds="Budget Row" data-name="Budget Row / {label}" data-variant="Status={status}" data-sizing="fill">
  <div class="row g3" data-name="Header">{icon}<span class="t-body-default fill">{label}</span><span class="t-label-default">${spent} <span class="c-secondary">/ ${limit}</span></span></div>
  <div class="bar" data-ds="Progress Bar" data-name="Progress Bar" data-variant="Status={status}"><i style="width:{pct}%; background:var({fill})"></i></div>
  <div class="row between" data-name="Footer">{note}{pct_label}</div>
</div>'''


def btn(label, kind="primary", size="", icon=None, only=False, name=None):
    cls = f"btn {kind} {size} {'only' if only else ''}".strip()
    variant = f"Type={kind.title()}, Size={'Sm' if size == 'sm' else 'Md'}, Icon={'Only' if only else ('Leading' if icon else 'None')}"
    inner = (ic(icon, "s16" if size == "sm" or not only else "") if icon else "") + ("" if only else label)
    aria = f' aria-label="{label}"' if only else ""
    return f'<button class="{cls}" data-ds="Button" data-name="Button / {name or label}" data-variant="{variant}"{aria}>{inner}</button>'


def search(placeholder, width=None, fill=False):
    style = f' style="width:{width}px"' if width else ""
    return (f'<div class="input row {"fill" if fill else "hug"}"{style} data-ds="Search Input" data-name="Search Input" '
            f'data-variant="State=Default">{ic("search", "s16")}<span class="t-body-default">{placeholder}</span></div>')


def chips(active="All"):
    items = ["All", "Income", "Expenses", "Groceries", "Dining", "Transport", "Shopping"]
    return "".join(
        f'<span class="chip row t-label-small {"on" if c == active else ""}" data-ds="Chip" data-name="Chip / {c}" '
        f'data-variant="Selected={"True" if c == active else "False"}">{c}</span>' for c in items)


def month_switch(label="October 2026"):
    # DS GAP: Month Switcher, composed from Ghost icon-only buttons + Label/Default
    return f'''<div class="row g1 hug" data-name="Month Switcher">
  {btn("Previous month", "ghost", "sm", "chev-l", True)}
  <span class="t-label-default" data-name="Month">{label}</span>
  {btn("Next month", "ghost", "sm", "chev-r", True)}
</div>'''


def segmented(active="Month"):
    return ('<div class="seg row t-label-small" data-ds="Segmented Control" data-name="Segmented Control / Period" data-variant="Items=3">'
            + "".join(f'<span class="{"on" if s == active else ""}">{s}</span>' for s in ("Week", "Month", "Year"))
            + "</div>")


def trend(text, direction, meaning, caption="vs last month"):
    arrow = "↑" if direction == "Up" else "↓"
    cls = "pos" if meaning == "Positive" else "neg"
    return f'''<div class="row g2" data-name="Trend">
  <span class="badge row t-label-small {cls}" data-ds="Trend Badge" data-name="Trend Badge" data-variant="Direction={direction}, Meaning={meaning}">{arrow} {text}</span>
  <span class="t-body-small c-tertiary">{caption}</span>
</div>'''


def stat_card(label, value, trend_html, variant, value_cls=""):
    return f'''<div class="card stat fill" data-ds="Stat Card" data-name="Stat Card / {label}" data-variant="Trend={variant}" data-sizing="fill">
  <span class="t-body-small c-secondary">{label}</span>
  <span class="t-heading-h2 {value_cls}">{value}</span>
  {trend_html}
</div>'''


STATS = [
    ("Income", "$6,420.00", trend("8.2%", "Up", "Positive"), "Up"),
    ("Spending", "$3,184.75", trend("4.1%", "Down", "Positive"), "Down"),
    ("Savings rate", "50.4%", trend("3.1 pts", "Up", "Positive"), "Up"),
]


def line_chart(height, width, labels=True):
    # 30-day balance; payroll jumps around Oct 12 and Oct 26. Points are defined on a 600x180 grid
    # and mapped to the real pixel size so the Figma importer doesn't have to scale the SVG.
    raw = [(0, 132), (50, 128), (100, 136), (150, 120), (200, 124), (250, 92), (300, 100),
           (350, 106), (400, 96), (450, 102), (500, 62), (550, 48), (600, 44)]
    pts = [(round(x / 600 * width, 1), round(y / 180 * height, 1)) for x, y in raw]
    line = "M" + " L".join(f"{x} {y}" for x, y in pts)
    area = line + f" L{width} {height} L0 {height} Z"
    grid = "".join(f'<line x1="0" x2="{width}" y1="{y}" y2="{y}" stroke="var(--border-subtle)" stroke-width="1"/>'
                   for y in (round(height * 0.17, 1), round(height * 0.5, 1), round(height * 0.83, 1)))
    x_axis = ""
    if labels:
        x_axis = ('<div class="row between t-body-small c-tertiary" data-name="X Axis">'
                  + "".join(f"<span>{d}</span>" for d in ("Sep 28", "Oct 5", "Oct 12", "Oct 19", "Oct 26")) + "</div>")
    axis_row = (f'<div class="row g3" data-name="X Axis Row"><div style="width:30px" class="hug"></div><div class="fill">{x_axis}</div></div>'
                if labels else "")
    return f'''<div class="col g2 chart" data-ds="Line Chart" data-name="Line Chart / Balance" data-sizing="fill">
  <div class="row g3 stretch" data-name="Plot">
    <div class="col between t-body-small c-tertiary hug" data-name="Y Axis" style="height:{height}px; width:30px"><span>$25k</span><span>$24k</span><span>$23k</span></div>
    <svg class="hug" width="{width}" height="{height}" viewBox="0 0 {width} {height}" style="width:{width}px; height:{height}px" role="img" aria-label="Balance over the last 30 days, rising from $23,082 to $24,318">
      {grid}
      <path d="{area}" fill="var(--text-positive)" fill-opacity="0.12"/>
      <path d="{line}" fill="none" stroke="var(--text-positive)" stroke-width="2" stroke-linejoin="round"/>
    </svg>
  </div>
  {axis_row}
</div>'''


def donut(size):
    import math
    total = sum(b[1] for b in BUDGETS)
    c, r, sw = size / 2, size / 2 - 8, 16
    gap = 0.03  # radians between segments
    segs, a0 = [], -math.pi / 2
    for name, spent, _, color, _ in BUDGETS:
        sweep = spent / total * 2 * math.pi
        a1 = a0 + sweep - gap
        x0, y0, x1, y1 = c + r * math.cos(a0), c + r * math.sin(a0), c + r * math.cos(a1), c + r * math.sin(a1)
        large = 1 if sweep - gap > math.pi else 0
        segs.append(f'<path d="M{x0:.2f} {y0:.2f} A{r:.2f} {r:.2f} 0 {large} 1 {x1:.2f} {y1:.2f}" fill="none" '
                    f'stroke="var({color})" stroke-width="{sw}"/>')
        a0 += sweep
    return f'''<div class="hug" data-ds="Donut Chart" data-name="Donut Chart / Spending" style="position:relative; width:{size}px; height:{size}px">
  <svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" role="img" aria-label="Spending by category">
    <circle cx="{c:g}" cy="{c:g}" r="{r:g}" fill="none" stroke="var(--surface-raised)" stroke-width="{sw}"/>{"".join(segs)}
  </svg>
  <div class="col" data-name="Center Label" style="position:absolute; inset:0; align-items:center; justify-content:center">
    <span class="t-heading-h2">$1,532</span><span class="t-body-small c-secondary">spent</span>
  </div>
</div>'''


def legend():
    total = sum(b[1] for b in BUDGETS)
    rows = "".join(
        f'''<div class="row g3" data-name="Legend Row / {BUDGET_LABEL.get(n, n)}"><i class="dot" style="background:var({c})"></i>
  <span class="t-body-default fill">{BUDGET_LABEL.get(n, n)}</span><span class="t-body-small c-tertiary">{round(s / total * 100)}%</span>
  <span class="t-label-default r" style="width:56px">${s}</span></div>'''
        for n, s, _, c, _ in BUDGETS)
    return f'<div class="col g3 fill" data-name="Legend" data-sizing="fill">{rows}</div>'


def sidebar(active):
    items = [("Dashboard", "home"), ("Transactions", "list"), ("Budget", "pie"), ("Settings", "settings")]
    nav = "".join(
        f'<a class="nav-item row t-label-default {"active" if n == active else ""}" data-ds="Nav Item" data-name="Nav Item / {n}" '
        f'data-variant="State={"Active" if n == active else "Default"}, Viewport=Desktop">{ic(i)}{n}</a>' for n, i in items)
    return f'''<aside class="sidebar col" data-ds="Sidebar" data-name="Sidebar" data-sizing="fixed">
  <div class="logo row" data-name="Logo"><div class="logo-mark row">{ic("wallet", "s16")}</div><span class="t-heading-h3">Tally</span></div>
  <nav class="col g1" data-name="Nav">{nav}</nav>
  <div class="user-block row" data-name="User">
    <div class="avatar s32 row t-label-small" data-ds="Avatar" data-name="Avatar" data-variant="Size=32">JL</div>
    <div class="col fill"><span class="t-label-default">Jordan Lee</span><span class="t-body-small c-tertiary">jordan@tally.app</span></div>
  </div>
</aside>'''


def tabbar(active):
    items = [("Home", "home"), ("Transactions", "list"), ("Budget", "pie"), ("Profile", "user")]
    tabs = "".join(
        f'<a class="tab col t-label-small {"active" if n == active else ""}" data-ds="Nav Item" data-name="Nav Item / {n}" '
        f'data-variant="State={"Active" if n == active else "Default"}, Viewport=Mobile">{ic(i, "s24")}<span>{n}</span></a>' for n, i in items)
    return f'<nav class="tabbar row" data-ds="Tab Bar" data-name="Tab Bar" data-sizing="fill">{tabs}</nav>'


STATUS_BAR = '''<div class="status-bar row" data-name="Status Bar" data-sizing="fill">
  <span class="t-label-default">9:41</span>
  <div class="status-icons row" data-name="Indicators"><i></i><i></i><i style="width:24px"></i></div>
</div>'''


def mobile_topbar(title_html, actions_html):
    return f'''<header class="topbar-m row" data-ds="Top Bar" data-name="Top Bar" data-variant="Viewport=Mobile" data-sizing="fill">
  {title_html}
  {actions_html}
</header>'''


def desktop_topbar(title, subtitle, actions_html):
    return f'''<header class="topbar-d row" data-ds="Top Bar" data-name="Top Bar" data-variant="Viewport=Desktop" data-sizing="fill">
  <div class="col fill" data-name="Title"><h1 class="t-heading-h1">{title}</h1><span class="t-body-default c-secondary">{subtitle}</span></div>
  <div class="row g3" data-name="Actions">{actions_html}</div>
</header>'''


def card_head(title, action_html=""):
    return f'<div class="card-head row" data-name="Card Header"><h2 class="t-heading-h2 fill">{title}</h2>{action_html}</div>'


# ---------- screens ----------
def balance_block():
    return f'''<div class="col g2" data-name="Balance">
  <span class="t-body-small c-secondary">Total balance</span>
  <span class="t-display-amount">$24,318.52</span>
  {trend("$1,236.40 (5.4%)", "Up", "Positive")}
</div>'''


def attention_rows(small):
    order = ["Dining", "Transport", "Groceries"]
    rows = [b for name in order for b in BUDGETS if b[0] == name]
    return "".join(f'<div class="list-row col" data-name="Row">{budget_row(b, small)}</div>' for b in rows)


def dashboard(viewport):
    if viewport == "desktop":
        recent = "".join(txn_row(t, "Mobile") for t in RECENT)  # compact rows inside a half-width card
        body = f'''
{desktop_topbar("Good morning, Jordan", "Tuesday, October 27", search("Search", 240) + btn("Notifications", "secondary", "", "bell", True) + btn("Add transaction", "primary", "", "plus"))}
<div class="row g6 stretch" data-name="Row / Overview" data-sizing="fill">
  <section class="card fill" style="flex-grow:2" data-ds="Card" data-name="Card / Balance" data-sizing="fill">
    <div class="row between top" data-name="Header">{balance_block()}{segmented()}</div>
    {line_chart(200, 699)}
  </section>
  <div class="col g6 hug" style="width:320px" data-name="Stats" data-sizing="fixed">
    {"".join(stat_card(*s) for s in STATS)}
  </div>
</div>
<div class="row g6 top" data-name="Row / Details" data-sizing="fill">
  <section class="card flush fill" data-ds="Card" data-name="Card / Budgets Needing Attention" data-variant="Padding=None">
    {card_head("Budgets needing attention", btn("View budget", "ghost", "sm"))}
    {attention_rows(False)}
  </section>
  <section class="card flush fill" style="flex-grow:1.3" data-ds="Card" data-name="Card / Recent Transactions" data-variant="Padding=None">
    {card_head("Recent transactions", btn("View all", "ghost", "sm"))}
    <div class="col" data-name="List">{recent}</div>
  </section>
</div>'''
        return desktop_frame("Dashboard", body)

    recent = "".join(txn_row(t, "Mobile") for t in RECENT)
    content = f'''
<section class="card" data-ds="Card" data-name="Card / Balance" data-sizing="fill">
  {balance_block()}
  {segmented()}
  {line_chart(120, 274, labels=False)}
</section>
<div class="row g3 hscroll" data-name="Stats" data-sizing="fill">
  {"".join(stat_card(*s) for s in STATS)}
</div>
<section class="card flush" data-ds="Card" data-name="Card / Budgets Needing Attention" data-variant="Padding=None">
  {card_head("Needs attention", btn("View budget", "ghost", "sm"))}
  {attention_rows(True)}
</section>
<section class="card flush" data-ds="Card" data-name="Card / Recent Transactions" data-variant="Padding=None">
  {card_head("Recent transactions", btn("View all", "ghost", "sm"))}
  <div class="col" data-name="List">{recent}</div>
</section>'''
    title = '''<div class="row g3 fill" data-name="Greeting">
  <div class="avatar row t-label-small" data-ds="Avatar" data-name="Avatar" data-variant="Size=40">JL</div>
  <div class="col"><span class="t-body-small c-secondary">Good morning</span><span class="t-heading-h3">Jordan Lee</span></div>
</div>'''
    return mobile_frame("Dashboard", mobile_topbar(title, btn("Notifications", "secondary", "", "bell", True)), content, "Home")


def transactions(viewport):
    if viewport == "desktop":
        groups = ""
        for label, total, pos, ts in DAYS:
            groups += f'''<div class="day-head row" data-name="Day Header / {label}"><span class="t-label-small fill">{label.upper()}</span>
  <span class="t-label-small {"c-positive" if pos else ""}">{total}</span></div>{"".join(txn_row(t, "Desktop") for t in ts)}'''
        body = f'''
{desktop_topbar("Transactions", "142 transactions in October", btn("Export", "secondary", "", "download") + btn("Add transaction", "primary", "", "plus"))}
<div class="row g6 stretch" data-name="Row / Summary" data-sizing="fill">
  {stat_card("Money in", "$6,420.00", trend("8.2%", "Up", "Positive"), "Up")}
  {stat_card("Money out", "−$3,184.75", trend("4.1%", "Down", "Positive"), "Down")}
  {stat_card("Net", "+$3,235.25", trend("$548.20", "Up", "Positive"), "Up", "c-positive")}
</div>
<section class="card flush" data-ds="Card" data-name="Card / Transactions" data-variant="Padding=None" data-sizing="fill">
  <div class="row g4" style="padding:var(--space-5) var(--space-6)" data-name="Toolbar">
    {search("Search merchant or amount", 320)}
    <div class="row g2 fill" data-name="Filters">{chips()}</div>
    {month_switch()}
  </div>
  <div class="thead row t-label-small" data-name="Table Header">
    <span class="fill">MERCHANT</span><span class="col-cat">CATEGORY</span><span class="col-acct">ACCOUNT</span>
    <span class="col-date">DATE</span><span class="col-amt row">AMOUNT</span>
  </div>
  <div class="col" data-name="List">{groups}</div>
</section>'''
        return desktop_frame("Transactions", body)

    groups = ""
    for label, total, pos, ts in DAYS:
        groups += f'''<div class="col g2" data-name="Day / {label}">
  <div class="day-head row" data-name="Day Header"><span class="t-label-small fill">{label.upper()}</span><span class="t-label-small {"c-positive" if pos else ""}">{total}</span></div>
  <section class="card flush" data-ds="Card" data-name="Card / Day" data-variant="Padding=None">{"".join(txn_row(t, "Mobile") for t in ts)}</section>
</div>'''
    content = f'''
{search("Search transactions", fill=False).replace('class="input row hug"', 'class="input row"')}
<div class="row g2 hscroll" data-name="Filters" data-sizing="fill">{chips()}</div>
<div class="row between" data-name="Period">
  {month_switch()}
  <span class="t-body-small c-secondary"><span class="c-positive">+$6,420</span> · −$3,185</span>
</div>
{groups}'''
    return mobile_frame("Transactions", mobile_topbar('<h1 class="t-heading-h2 fill">Transactions</h1>', btn("Add transaction", "primary", "", "plus", True)), content, "Transactions")


def budget_summary():
    return f'''<div class="col g2" data-name="Total">
  <span class="t-body-small c-secondary">Spent of $1,900 budgeted</span>
  <span class="t-display-amount">$1,532</span>
</div>
<div class="bar" data-ds="Progress Bar" data-name="Progress Bar / Overall" data-variant="Status=On Track"><i style="width:81%; background:var(--text-positive)"></i></div>
<div class="row g4" data-name="Breakdown">
  <div class="col g1 fill"><span class="t-body-small c-tertiary">Budgeted</span><span class="t-label-default">$1,900</span></div>
  <div class="col g1 fill"><span class="t-body-small c-tertiary">Spent</span><span class="t-label-default">$1,532</span></div>
  <div class="col g1 fill"><span class="t-body-small c-tertiary">Left</span><span class="t-label-default c-positive">$368</span></div>
</div>
<div class="row g2" data-name="Status Counts">
  <span class="badge pos row t-label-small" data-ds="Trend Badge" data-name="Badge / On Track" data-variant="Direction=None, Meaning=Positive">3 on track</span>
  <span class="badge row t-label-small" style="background:var(--surface-raised); color:var(--chart-3)" data-name="Badge / Near Limit">1 near limit</span>
  <span class="badge neg row t-label-small" data-ds="Trend Badge" data-name="Badge / Over" data-variant="Direction=None, Meaning=Negative">1 over</span>
</div>'''


def budget(viewport):
    rows_d = "".join(f'<div class="list-row col" data-name="Row">{budget_row(b)}</div>' for b in BUDGETS)
    if viewport == "desktop":
        body = f'''
{desktop_topbar("Budget", "12 days left in October", month_switch() + btn("New budget", "primary", "", "plus"))}
<div class="row g6 stretch" data-name="Row / Overview" data-sizing="fill">
  <section class="card fill" data-ds="Card" data-name="Card / Summary" data-sizing="fill">
    {card_head("October budget")}
    {budget_summary()}
  </section>
  <section class="card fill" data-ds="Card" data-name="Card / Spending by Category" data-sizing="fill">
    {card_head("Spending by category")}
    <div class="row g8" data-name="Content">{donut(176)}{legend()}</div>
  </section>
</div>
<section class="card flush" data-ds="Card" data-name="Card / Categories" data-variant="Padding=None" data-sizing="fill">
  {card_head("Categories", btn("Edit budgets", "ghost", "sm"))}
  {rows_d}
</section>'''
        return desktop_frame("Budget", body)

    rows_m = "".join(f'<div class="list-row col" data-name="Row">{budget_row(b, small=True)}</div>' for b in BUDGETS)
    content = f'''
<div class="row between" data-name="Period">{month_switch()}<span class="t-body-small c-secondary">12 days left</span></div>
<section class="card" data-ds="Card" data-name="Card / Summary" data-sizing="fill">{budget_summary()}</section>
<section class="card" data-ds="Card" data-name="Card / Spending by Category" data-sizing="fill">
  {card_head("Spending by category")}
  <div class="row" style="justify-content:center" data-name="Chart">{donut(160)}</div>
  {legend()}
</section>
<section class="card flush" data-ds="Card" data-name="Card / Categories" data-variant="Padding=None">
  {card_head("Categories", btn("Edit", "ghost", "sm"))}
  {rows_m}
</section>'''
    return mobile_frame("Budget", mobile_topbar('<h1 class="t-heading-h2 fill">Budget</h1>', btn("New budget", "primary", "", "plus", True)), content, "Budget")


# ---------- frames ----------
def page(title, frame_html):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<!-- Draft for projects/finance-tracker. DS: ds-finance-variables, ds-finance-type, ds-finance-components.
     data-name = Figma layer name, data-ds = component to instance, data-sizing = fill/hug/fixed. -->
<style>{CSS}</style>
</head>
<body>
{frame_html}
</body>
</html>
'''


def desktop_frame(screen, body):
    active = {"Dashboard": "Dashboard", "Transactions": "Transactions", "Budget": "Budget"}[screen]
    return f'''<div class="frame desktop" data-name="{screen} — Desktop — v1" data-sizing="fixed">
{sidebar(active)}
<main class="main col" data-name="Main" data-sizing="fill">{body}
</main>
</div>'''


def mobile_frame(screen, topbar, content, tab):
    return f'''<div class="frame mobile" data-name="{screen} — Mobile — v1" data-sizing="fixed">
{STATUS_BAR}
{topbar}
<main class="scroll" data-name="Content" data-sizing="fill">{content}
</main>
{tabbar(tab)}
</div>'''


SCREENS = {"dashboard": dashboard, "transactions": transactions, "budget": budget}
for slug, fn in SCREENS.items():
    for vp in ("mobile", "desktop"):
        title = f"{slug.title()} {vp.title()}"
        (OUT / f"{slug}-{vp}.html").write_text(page(title, fn(vp)), encoding="utf-8")
        print("wrote", f"{slug}-{vp}.html")
