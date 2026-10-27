# Design Systems

One folder per design system: `design-systems/[slug]/`, created by `/train-design-system`.

```
[slug]/
├── source.md            ← Figma links (file, variables table frame, type frame, component pages)
├── variables-table.md   ← extracted: name | light | dark | when to use
├── type-scale.md        ← extracted text styles + desktop/mobile values
├── components.md        ← extracted inventory: group → component → variants/properties
└── gaps.md              ← things the DS lacks that designs keep needing (DS GAP items)
```

The **skills** Claude actually reads live in `.claude/skills/ds-[slug]-variables/`,
`ds-[slug]-type/`, `ds-[slug]-components/`. The files here are the human-readable source
those skills were built from — re-run `/train-design-system [slug] --step=<n>` after the
Figma DS changes.

Copy `_template/` to start one by hand.
