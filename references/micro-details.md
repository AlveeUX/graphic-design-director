# Micro-detail audit

Run at stage 13 or for any polish request. Report issues as a list with layer names and
exact values **before** fixing anything. Then fix only what the director approves.

## Spacing and alignment
- [ ] Every gap is a step on the spacing scale; no odd values like 13 or 27 without a reason.
- [ ] Space inside groups is clearly smaller than space between groups.
- [ ] Shared edges align exactly; near-misses are fixed or made clearly different.
- [ ] Optical alignment checked: round and pointed shapes, play icons, quotation marks,
      and text next to icons usually need a small nudge.
- [ ] Margins are equal unless the asymmetry is deliberate.

## Shape
- [ ] Nested radius: inner radius = outer radius − padding (never below 0).
- [ ] One radius family across the design; pills only where they mean something.
- [ ] Stroke widths from one scale; icon stroke matches text weight.
- [ ] Icons share one style, grid and stroke; none mixed from different sets.

## Colour and gradients
- [ ] Every colour is a variable; accent used only where it carries meaning.
- [ ] Gradients stay within a close hue range or cross deliberately; no muddy middle.
- [ ] No visible banding (check on a phone; add fine grain if needed).
- [ ] One gradient angle across the system.
- [ ] Text contrast measured, including over images at the worst point.

## Shadows and light
- [ ] One light direction for every shadow, highlight, photo and 3D object.
- [ ] Shadow softness grows with distance; shadow colour is tinted, not pure black.
- [ ] No shadow used only as decoration.

## Typography
- [ ] Type sizes from the scale; no more than 2 families without a reason.
- [ ] Large headlines kerned by eye (check AV, To, LT, numerals).
- [ ] Display sizes with slightly tighter tracking; small caps and all-caps slightly wider.
- [ ] No widows, orphans or awkward breaks in headlines; line breaks follow meaning.
- [ ] Line length and leading comfortable for the format and script.
- [ ] Hanging punctuation where it affects alignment.

## Images
- [ ] Sharp at final size; no upscaling artefacts.
- [ ] Colour grade consistent across all images.
- [ ] Cut-outs clean at 200%; no fringes.

## Final view
- [ ] Viewed at 100%, then at real size on a phone or printed at actual size.
- [ ] Squint test: the hierarchy still reads when blurred.
- [ ] Greyscale test: the hierarchy holds without colour.
