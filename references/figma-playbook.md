# Figma playbook

Read before the first Figma write in a session. Follow the Figma MCP server's own
instructions and skills (open a file session first; load `figma-use` before any write).

## Page structure

Create these pages in a new project file. In an existing file, work only on the page the
director names, and add missing pages only if asked.

| Page | Holds |
| --- | --- |
| `00 Brief` | One-sentence brief, deliverables, open questions |
| `01 References` | References, examples shown, competitor map |
| `02 Decode` | One frame per reference: grid, traced layers, layer table, lens notes |
| `03 Idea` | Candidate ideas, chosen idea, keep/change table |
| `04 Sketches` | Photos of paper thumbnails |
| `05 Mood board` | Mood board and variables list |
| `06 Design` | Working design, built layer by layer |
| `07 Options` | Element alternatives side by side |
| `08 System and sizes` | Components and every format |
| `09 Present` | Directions with rationale |
| `10 Export` | Final frames ready for export |

## Naming

- Layers: `section/element/state`, for example `hero/headline`, `hero/cta/default`,
  `bg/texture`.
- Frames: `ref-01_decode`, `post_1080x1350_v2`.
- No "Rectangle 12" or "Frame 48" left by handoff.

## Decode procedure (stage 3)

1. **Real size.** Create a frame at the reference's true output size (for example
   1080x1350 for a 4:5 feed post). Place the reference inside it at 100%. If the image is
   a cropped or scaled screenshot, say so and treat values as estimates.
2. **Outer structure.** Measure the top, right, bottom and left margins. Find columns,
   gutters and the vertical rhythm. Add a layout grid or guides that match.
3. **Trace.** On a locked layer above the image, draw a named rectangle over every
   element: background zones, main visual, headline, subhead, body, cta, icons, logo,
   decorative shapes. For text, note family guess, weight, size, leading, tracking, case.
4. **Read exact values** from the traced nodes: x, y, width, height, gaps between
   neighbours, radius, stroke width, opacity, fills and gradient stops, shadow values.
5. **Find the system behind the numbers.** Base spacing unit (often 4 or 8), type scale
   ratio, radius steps, recurring angles. Note values that break the system on purpose.
6. **Layer inventory.** Fill the table in `templates/decode-report.md`.
7. **Hide, don't delete,** the original image so the trace can be checked.

If the reference is already a Figma file, read its real nodes directly instead of
tracing.

## Variables

Create collections in this order so later layers can use them:

- `color/primitive` (raw values) and `color/semantic` (bg, surface, text, accent,
  border). Bind designs to semantic colours only.
- `space` (from the base unit), `radius`, `stroke`.
- `type` (size, line height, tracking per level) or text styles.
- Effects (shadow, blur) as styles, with one light direction for the whole project.

Every value in `06 Design` must come from a variable or style. Off-token values are
defects in stage 13.

## Building

- Use auto layout for anything that repeats or will be resized. Use constraints for
  one-off art.
- Set type as live text, with real copy. Never generate text inside an image.
- **AI-generated images** are for backgrounds, textures, 3D objects and illustration
  drafts only. Generate each element separately on a plain or transparent background,
  then compose in Figma. Check at 200% for hands, faces, product details, fake logos and
  melted edges. Record the prompt in the layer's description for reuse.
- Match light direction and colour temperature across photos, 3D and shadows.
- For bilingual work (for example Bangla and English), pair fonts by visual weight and
  x-height, give the taller script more leading, and check that all conjuncts and
  diacritics render.

## Tool-call economy

Figma limits MCP read calls by plan and seat, so:

- Decode each reference once. Store the numbers in the decode report and variables and
  reuse them instead of re-reading frames.
- Read a whole frame in one call rather than node by node.
- Batch related writes into one script.
- If a limit is hit, say so and continue with specs and plans until it resets.
