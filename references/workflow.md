# Workflow: 16 stages in 5 phases

Each stage lists what the director does, what Claude does, the output and the gate.
Do not move to the next stage until the gate passes. Tracks (quick, standard, deep)
decide which stages run; see `SKILL.md` section 3.

---

## Phase A: Understand

### 1. Brief intake
- **Director:** asks "why?" until the business problem is clear (a logo request is often
  "people don't trust us yet").
- **Claude:** turns notes into `templates/brief.md` on page `00 Brief`. Lists every
  unanswered question: audience, deliverables, sizes, deadline, brand rules, languages and
  scripts, budget for stock or fonts, where it will be seen.
- **Output:** one-sentence brief. Example: "Make a regional brand look as trustworthy as
  a national bank to first-time buyers."
- **Gate:** the director (and client) agree with the sentence.

### 2. Research and references
- **Director:** collects the client's references. If there are none, shows 6-9 examples
  across clearly different directions and lets the client pick 2-3.
- **Claude:** places references on `01 References`, each labelled with its source. Maps
  3-5 competitors: dominant colours, type style, imagery style, tone, layout habits.
  Marks which visual territory is overcrowded and which is empty.
- **Output:** reference set and competitor map.
- **Gate:** you can say in one line what every competitor looks like and where the empty
  space is.

## Phase B: Decode

### 3. Decode in Figma
- **Director:** checks the trace and corrects it.
- **Claude:** follows the decode procedure in `references/figma-playbook.md`:
  real-size frame, grid and margins, traced named layers, exact values, layer inventory.
  Writes `templates/decode-report.md` per reference on `02 Decode`.
- **Output:** one decode frame and report per reference.
- **Gate:** every element is named and measured. Anything estimated is labelled.

### 4. Analyse with four lenses
- **Director:** decides which findings matter.
- **Claude:** runs `references/four-lenses.md` on each reference. Then compares all
  references and writes the **shared pattern**: what they have in common that the client
  is responding to (for example "large calm negative space with one saturated accent and
  a heavy grotesk headline").
- **Output:** lens notes beside each decode frame; shared pattern sentence.
- **Gate:** the shared pattern fits in one sentence.

## Phase C: Decide

### 5. Crack the strong idea
- **Claude:** proposes 2-3 candidate ideas in `templates/idea-gate.md`. Each has the
  idea sentence, the evidence (which findings support it), why it suits the brief, and
  the risk. Then **stops**.
- **Director:** picks one, or asks for more.
- **Output:** the strong idea in one sentence on `03 Idea`.
- **Gate:** the idea explains *why* the design works, without naming a style.

### 6. Keep the why, change the how
- **Director and Claude:** fill `templates/keep-change.md`. Keep = the principle. Change =
  colour, shape language, imagery, type, composition, motif.
- **Claude:** flags anything too close to a reference or competitor (same layout plus
  same palette plus same motif is a copy). Checks font and image licences for the use.
- **Gate:** no element copied; licences known.

### 7. Client alignment
- **Claude:** drafts the alignment message (`references/client-communication.md`).
- **Director:** sends it.
- **Gate:** the client says yes before visual design starts. This prevents most revision
  rounds.

## Phase D: Create

### 8. Sketch on paper
- **Director:** 20-50 thumbnails, fast, no software. Picks 2-3.
- **Claude:** no generation here. Offers to place photos of the sketches on `04 Sketches`
  and to note how each one serves the idea.
- **Gate:** each chosen sketch serves the strong idea.

### 9. Mood board and tokens
- **Director:** chooses colour, type, imagery style and texture.
- **Claude:** builds the board on `05 Mood board`. Creates Figma variables from the decode
  numbers and the director's choices (see `figma-playbook.md`, Variables).
- **Gate:** the director could defend every token to the client.

### 10. Build layer by layer
- **Order:** background, grid and layout, main visual, typography, icons and
  illustrations, micro details.
- **Claude:** builds on `06 Design` with auto layout and variables, naming every layer.
  Uses AI images only for backgrounds, textures, 3D or illustration drafts. Sets all type
  as live text. Shows each layer for approval when the director is present.
- **Gate:** each layer approved before the next starts. Changing a lower layer later
  means re-checking everything above it.

### 11. Element options
- **Claude:** builds 2-3 alternatives per element on `07 Options`, side by side, at real
  size. Examples: gradient (linear, mesh, flat colour with grain), radius (0, 8-12,
  pill), image (photo, 3D, illustration), headline (grotesk, serif, condensed).
- **Director:** chooses by the idea, not by taste.
- **Gate:** each choice ties back to the idea.

### 12. Targeted refinement
- **Director:** gives each tweak as layer + property + value + reason + what stays.
- **Claude:** changes exactly that and reports what changed.
- **Gate:** nothing else moved.

### 13. Micro-detail pass
- **Claude:** runs `references/micro-details.md` and `references/anti-slop.md`, lists
  every issue with layer names, and waits before fixing.
- **Director:** makes the final optical calls at 100% and at real size.
- **Gate:** zero off-token values; reads well on a phone or at print size.

## Phase E: Deliver

### 14. System and sizes
- **Claude:** turns the design into components and produces every format on
  `08 System and sizes` (`references/deliverables.md`). Re-composes, never just scales.
- **Gate:** the idea survives at the smallest and largest size.

### 15. Present
- **Claude:** builds `09 Present`: 2-3 directions maximum, each with a one-line rationale
  tied to the brief and the client's references.
- **Director:** tells the story and reads the client.
- **Gate:** the client chooses a direction.

### 16. Handoff and learning
- **Claude:** prepares `10 Export` (formats, colour space, scales, file names), cleans the
  file (no unnamed layers, no hidden junk, no detached styles), then, for
  approved contributors only, records the run log (`SKILL.md` section 7).
- **Gate:** exports match the spec; a contributor's run log is written and validated.
