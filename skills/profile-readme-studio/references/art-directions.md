# Art directions and section planning

Two decisions make a profile personal: **how it looks** (the art direction)
and **what it says** (which cards exist). Both come from the person, never
from a template. No two people should get the same profile.

---

## Part 1 · Art direction

An art direction is a small set of drawing decisions applied to every card.
Derive it from three signals, in this order:

1. **Their reference** (portfolio, image, brand): the strongest signal.
2. **Their personality** (the tone they chose, how they write, what they joke about).
3. **Their niche** (what their audience expects, and where surprising them helps).

### The decisions

| Decision | Options (examples) |
|---|---|
| Corner radius | 0 sharp · 4 editorial · 10 technical · 20 friendly · 32 bubbly |
| Background | flat surface · soft gradient · tinted paper · dark stage |
| Texture | none · dot grid · square grid · column hairlines · scanlines · paper grain (noise filter) |
| Decoration | organic blobs + stars · flat geometric shapes · hairline marks · pixels · none |
| Frame | tinted 2px · hairline · heavy ink 3px with hard shadows · no frame |
| Type | humanist sans · geometric sans · serif display · monospace everywhere |
| Hero concept | floating cards · magazine cover · terminal · poster · stage · *something new* |
| Motion | lively · calm · none, and its character (bouncy, linear, typewriter) |

### Built into the kit

Set `"style": {"direction": "<name>"}` in `brand.json`, then override any
decision: `"style": {"direction": "poster", "radius": 12, "texture": "dots"}`.

| Direction | Look | Hero | Suits |
|---|---|---|---|
| `soft` | gradient paper, rounded 20, blobs and stars, tinted frame | floating profile card, "currently" note, badge | product, design, front-end, friendly generalists |
| `editorial` | flat paper, 4px corners, column hairlines, serif display, plus marks | magazine cover: huge name with accent full stop, three fact columns | writers, data journalists, researchers, senior ICs |
| `terminal` | flat paper, dot grid, monospace everywhere, no decoration | identity + terminal typing an intro | back-end, SRE, security, CLI and systems people |
| `poster` | flat, sharp, square grid, heavy ink outlines, hard shadows, flat shapes | stacked uppercase name, floating shapes, ink marquee | game dev, creative coders, bold personal brands |
| `stage` *(hero/footer option)* | dark stage with orbit monogram and ticker | | anyone who wants a dramatic night look |

These are **starting points**. Always adjust at least the palette, the
hero concept or the art to the person. When none fits, invent a direction.

### Directions to invent with hand-drawn masters

| Direction | Recipe |
|---|---|
| **Blueprint** | deep blue paper, white hairline grid, dimension lines with arrows, labels in mono caps, `draw` animations |
| **Notebook** | lined paper texture, a red margin line, handwritten-feel headings (rounded system font, slight rotation), tape strips on cards |
| **Pixel / retro** | 8px grid, shapes made of rects only, no anti-aliased curves, `steps()` animations, CRT scanline texture |
| **Aurora glass** | dark background, two or three huge blurred gradient circles (`feGaussianBlur`), translucent cards with 1px light borders |
| **Swiss grid** | strict 12 columns, one huge number or word per card, red accent, everything flush left |
| **Botanical** | leaf and stem line drawings (`draw`), earthy palette, generous whitespace |
| **Circuit** | traces with 45° turns, pads and vias, signals pulsing along paths (dash offset) |
| **Zine / collage** | rotated cards, cut-paper shapes, halftone dot texture, sticker labels |
| **Map / travel** | contour lines, a dashed route connecting milestones, location pins |
| **Studio / music** | waveforms, faders, a timeline playhead |

Write each invented direction as a short spec before drawing:

```
Direction  "Blueprint"
Radius     6 · Background deep blue paper (accent_strong in both themes) · Texture 20px hairline grid
Decor      dimension lines, small crosshair marks · Frame hairline in on_night2
Type       mono for labels, geometric sans for headings
Hero       an exploded drawing of their main project with callout labels
Motion     lines draw in once, crosshair blinks
```

Then draw at least the hero by hand (`assets/src/hero.svg`) and let the
generated cards inherit the closest built-in direction with overrides.

### Rules

- **Never copy another person's identity**, including the sample personas
  in this repository and the author's own profile. Use what you learn from
  references (energy, density, color temperature), not their art or layout.
- **One direction per profile.** Mixing a terminal hero with a poster footer
  looks accidental.
- **Contrast over vibe.** If a direction makes text hard to read in either
  theme, change the direction, not the contrast rule.

---

## Part 2 · Planning the sections

There is no fixed number of cards. A profile can be a single hero, or nine
cards. Start from **what the profile must achieve**, then pick the fewest
cards that achieve it.

### Goal → cards

| The person wants to… | Core cards | Often useful |
|---|---|---|
| **get hired** | hero, about, stack, featured projects | principles, activity, footer with "open to work" |
| **win freelance clients** | hero, services, featured work, footer CTA | testimonials (real), process (how we work) |
| **grow an open-source project** | hero, project spotlight, contribute/sponsor | activity, roadmap, daily tip about the project |
| **build an audience (DevRel, creator)** | hero, latest content, talks & writing | daily card, footer with newsletter |
| **document a learning journey (student)** | hero, learning path/timeline, currently | daily "TIL" card, activity |
| **just look great and be findable** | hero, about, footer | one daily card |
| **show off a craft** | hero, gallery of work (screenshots as data URIs) | process, tools |

Ask what they want people to *do* after visiting (hire, contact, star, read,
follow). The footer and the hero should both point there.

### Card catalog

Generated by the kit: `hero`, `about`, `stack`, `pillars`, `daily`,
`telemetry`, `footer`, `divider`.

Draw by hand when needed (recipes in `svg-cookbook.md`, section 6):
`projects`, `services`, `timeline`, `currently`, `talks`, `testimonials`,
`learning-path`, `gallery`, `sponsor`, `roadmap`, `now-playing` (static),
`stats-of-a-project` (from their own data), anything their niche suggests.

### Sizing the profile

- 3–6 cards is the sweet spot; past 7, each extra card must earn its place.
- Dividers between every card are optional: use them only if the cards
  feel crowded, and never with the `poster` direction.
- Headings (`"heading"` in `sections`) are real markdown: searchable, good
  for screen readers. Use them for cards whose purpose is not obvious.
- Put the most important card right after the hero.
