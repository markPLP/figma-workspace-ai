# Prompt Patterns That Work

The skills already use these; they're here so you can prompt directly when you need to.

## Train — variables
> Please study all of the Figma variables inside this table: [frame link]. After coming to an
> elite understanding of the variables, their values, their naming, and when they are used,
> build a skill that trains Claude on when to use different variables for future designs.
> Do **not** include type styles or type variables. Only surface, border, text and icon.
> One MD file per group, plus common pairings.

## Train — type
> Please study all the text styles in our design system: [frame link]. Note every variable
> applied to the styles and its value on desktop and mobile. Build a skill that tells Claude
> which styles are available when building new designs.

## Train — components (sequenced)
> Study these component groupings in order: form elements, navigation, data display. Do not
> move to the next group until you've mastered the current one. Study **components, their
> properties, variants, and anything associated with them.** Then build a skill on which
> components exist and when to use them, with one MD file per group.

(Without the ordering, the AI jumps into a nested atom, forgets to come back, and misses components.)

## Generate
> Using the reference examples attached, along with the ds-[x]-variables, ds-[x]-type and
> ds-[x]-components skills, build a page like this using our design system. Find what the
> references have in common — don't copy any one of them. Here is the DS file if you need it,
> but everything should be in the skills. Do not push to Figma yet; generate locally.

## Specific brief (after exploring)
> Four metric cards along the top: [A, B, C, D]. Below, a **line** chart (not bar) of [X]
> because [reason]. Then a full-width table of [Y] with search. [Viewport], [mode].

## Refine
> Here is another example I like [image]. Tweak the design toward it, keeping our DS.

## Push
> Push this to Figma at [page link]. Follow the design system — reference the text styles,
> variables and component skills. Use component instances, auto layout, bound variables.

## Batch edit
> Make the following changes: 1) … 2) … 3) … 4) …   (one prompt, not four)
