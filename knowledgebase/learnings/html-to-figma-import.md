# Learnings: HTML draft → Figma import, styles and components (free plan)

Source: finance-tracker, 2026-10-27. Applies to `html_to_figma` + `use_figma` on Starter/View seat (20 calls/month).

## Import quirks (`html_to_figma`)
- Frames land on the **same page** (`Page 1`) unless a `nodeId` is given. Re-importing doubles them. Delete old frames by exact ID.
- **SVG viewBox scaling and CSS rotation are ignored.** Icons clip, line charts and donuts break. Fix in the HTML: draw every SVG at final pixel size (viewBox = rendered px), explicit arc paths, no `transform: rotate`.
- `data-name` is ignored: layers come out as `Container` / `Text`. Rename afterwards, or accept it.
- Give `.frame` `flex:none`, and `.scroll > *` `flex:none`, or frames shrink and cards squash.
- ~15% of imported frames have no auto layout. Output has no variables, styles or components.
- Import all frames in **one call** with `cssSelector=.frame` (one combined HTML file).

## Styles pass (1 call is enough)
1. Scan unique fills, strokes and text (size/weight/line-height/spacing) across the frames.
2. Create paint + text styles from the DS skills, map by exact value, apply with `setFillStyleIdAsync`, `setStrokeStyleIdAsync`, `setTextStyleIdAsync`.
3. Audit: count text layers, fills, strokes without a style. Target 0.
- Odd sizes (12px Medium with 0 spacing) get mapped to the nearest style (here `Label/Small`). Note it.

## Design System page
- Build palette, type scale and components on a new page. Fonts: Inter styles are `Semi Bold`, not `SemiBold`.
- Rounded numbers in spec labels (`toFixed(2)`), or they show float noise.
- Component text properties share across variants: set **neutral defaults** ("Merchant name", "$0.00"), not real content.
- Swapping rows for instances: icons are not editable in an instance. Make each unique icon a component, add an `INSTANCE_SWAP` property (`addComponentProperty`) and bind the icon layer with `componentPropertyReferences = {mainComponent: key}`.
- Copy the old node's stroke (style + per-side weights) onto the instance, or dividers disappear.
- Swap only what has a clear match (rows, ghost buttons). Varied cards and table rows need new components first.

## Call budget (what things cost)
- Full job here: 2 imports, ~10 `use_figma`, 2 `get_metadata`, 1 session, plus screenshots. About 15 of 20 calls.
- Plan: 1 scan, 1 build, 1 audit. Combine read-only scans with the next write when safe.
- Download screenshots with `curl` to the job tmp dir, then Read them. One check per push.

## Process
- Fix issues in the HTML source (`build.py`), then re-import once. Never patch Figma one item at a time.
- Show the user the cost before each Figma call; log calls in `status.md`.
