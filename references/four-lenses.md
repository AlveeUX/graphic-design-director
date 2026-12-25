# The four lenses

Use at stage 4 and whenever auditing a design. For each lens, record only findings that
matter, each as: **what you see → why it works (or fails) → evidence (measurement or
layer)**. Skip items with nothing useful to say. Finish with the shared pattern.

## Lens 1: Design basics

- **Hierarchy:** what is seen first, second, third? Measure size ratios between levels
  (a 2:1 or larger ratio usually reads as clearly dominant). Is there exactly one
  dominant element?
- **Contrast:** size, weight, colour, shape, texture. Where is the strongest contrast,
  and does it land on the message?
- **Alignment:** which edges and axes are shared? Are there near-misses (off by a few
  pixels)?
- **Proximity:** is space inside a group clearly smaller than space between groups?
  Note the actual numbers.
- **Balance:** symmetrical, asymmetrical or radial? What counterweights the main visual?
- **Repetition and rhythm:** which colours, shapes, angles or intervals repeat? Is the
  rhythm regular, progressive or broken on purpose?
- **Negative space:** what share of the canvas is empty? Is it active (shapes the
  message) or leftover?
- **Proportion and scale:** image-to-text ratio, crop ratios, dramatic scale use.
- **Colour:** dominant, secondary and accent shares (for example 70/20/10). Harmony type.
  Where the accent is spent.
- **Typography:** type scale ratio, number of families and weights, line length, leading,
  tracking on display sizes.

## Lens 2: Gestalt perception laws

How eyes group things before reading.

- **Figure-ground:** is the subject instantly separate from the background? Any
  deliberate ambiguity?
- **Proximity and similarity:** what groups form, and are they the right groups?
- **Common region and uniform connectedness:** cards, panels, lines or shared shapes that
  bind elements.
- **Continuity:** what line or curve leads the eye, and where does it end?
- **Closure:** are shapes implied and completed by the viewer?
- **Prägnanz (simplicity):** what is the simplest shape the whole composition reads as?
  Squint or blur the design to find it.
- **Common fate:** for motion or sequences, what moves together?

## Lens 3: UX and behavioural laws

Most relevant to digital graphics, ads and anything with an action.

- **Von Restorff (isolation):** what is the one thing made different? Is it the thing
  that must be remembered?
- **Hick's law:** how many choices or messages compete? One graphic, one action.
- **Miller's law and chunking:** is information grouped into a few digestible chunks?
- **Jakob's law:** does it use patterns the audience already knows for this format?
- **Fitts's law:** for tappable graphics, is the target large and easy to reach?
- **Serial position:** are the first and last items the ones to remember?
- **Aesthetic-usability effect:** does polish raise trust here, or hide a weak message?
- **Reading patterns:** F, Z or centre-out for this format, and does the layout follow it?

## Lens 4: Practical and legal guardrails

- **Contrast (WCAG 2.x AA):** 4.5:1 for normal text; 3:1 for large text (about 24 px, or
  about 18.7 px bold) and for meaningful graphics and icons. Measure the real pair,
  including text over images at its worst point.
- **Colour-only meaning:** information must not depend on colour alone.
- **Legibility at real size:** minimum text size at the size people will actually see it.
- **Fonts:** licence covers the use (desktop, web, app, ad, logo, resale).
- **Images and illustrations:** stock licence covers commercial use and the audience
  size; model and property releases for identifiable people and places; AI-generated
  images checked for lookalike logos, characters or real people.
- **Intellectual property:** no copied layout, motif, mascot, slogan or trade dress from
  references or competitors.
- **Sector rules:** claims, disclaimers and mandatory text (finance, health, food,
  children). Flag for the client's legal check; don't invent the wording.

## Output format

```
Ref: ref-01
Top findings (max 5, most important first)
1. [lens] what → why → evidence
...
What the client is probably responding to: one line
Weak points to avoid carrying over: one line
```

Then, across all references:

```
Shared pattern: one sentence
```

The shared pattern matters more than any single reference. If the references disagree,
say so. That usually means the client is torn, and it's worth asking about at stage 7.
