# SVG cookbook

How to draw every card of the profile by hand, or customize the generated
ones. Read the rules first, then jump to the recipe you need. A visual
gallery of these recipes lives in `../examples/rendered/assets/gallery.svg` (light)
and `gallery-dark.svg`; regenerate it with `python examples/make_gallery.py`.

---

## 1 · What GitHub allows

Profile SVGs are shown through `<img>`. That sandbox decides everything:

| Works | Does not work |
|---|---|
| Shapes, paths, gradients, masks, clip paths, filters | JavaScript (`<script>`, `onclick`) |
| CSS `@keyframes` animations and SMIL `<animate>` | External fonts (`@import`, Google Fonts) |
| `@media (prefers-reduced-motion)` | External images (`href="https://…"`) |
| `data:` URI images (PNG/JPEG/WebP/SVG) | Links inside the SVG (wrap the `<picture>` in `<a>` instead) |
| System fonts through `font-family` stacks | Text selection, find-in-page, translation |
| `<picture>` + `prefers-color-scheme` in the README | `<foreignObject>` (inconsistent) |

Consequences:

- **Text is drawn, not typeset.** No wrapping: break lines yourself
  (`svgkit.wrap`). Widths are estimates: leave 10% slack.
- **Fonts come from the viewer's machine.** Use stacks
  (`'Segoe UI', 'SF Pro Display', -apple-system, 'Helvetica Neue', Arial, sans-serif`).
  Design so the card still works in Arial.
- **Everything important also exists as text** in the README (`alt`, a text link row).
- **GitHub caches images.** After a push, a hard refresh may be needed to see changes.

## 2 · Anatomy of a card

```
 0                                                              1000
 ┌──────────────────────────────────────────────────────────────┐ ─┐
 │  ● KICKER · 11–12px, caps, letter-spacing 3, accent          │  │ 40px padding
 │                                                              │  │
 │  Headline 28–34px bold, ink         ┌──────────────────┐     │  │
 │  ▬▬▬▬ accent rule 80×4              │  illustration    │     │  │  height:
 │  Body 14–16px, ink2, ≤ 5 lines      │  360–400 wide    │     │  │  hero 340
 │  — source / meta 12px ink3          │  float + 1 loop  │     │  │  cards 250–450
 │                                     └──────────────────┘     │  │
 │  MONO FOOTNOTE 9.5px, ink3                                    │  │
 └──────────────────────────────────────────────────────────────┘ ─┘
   radius 20–24 · 2px frame in accent at 18% opacity · clip everything to the frame
```

- **Canvas**: `width="1000"` and a matching `viewBox`; the README sets `width="100%"`.
- **Grid**: 40px outer margin; text column x = 40–560; art column x = 580–960.
- **Type scale**: 58 (hero name) · 34 (stat) · 30 (headline) · 21 (pillar title) ·
  15–17 (body) · 12 (kicker, pill) · 9.5 (mono meta). Bold only for name, headlines, titles.
- **Hierarchy test**: blur your eyes. You should see, in order: the headline,
  the art, the kicker. Nothing else should compete.

## 3 · Color tokens (light + dark for free)

Masters never contain hex. Use roles; `scripts/theme.py` fills them per theme.

| Role | Use for |
|---|---|
| `bg`, `bg2`, `surface` | card paper (gradient surface → bg → bg2), raised cards |
| `inset`, `line` | tracks, skeletons, borders, dividers |
| `ink`, `ink2`, `ink3` | headline, body, meta (all AA on the paper) |
| `accent`, `accent_strong`, `accent_soft`, `accent_wash` | brand: text/marks, deep fills, soft shapes, big background washes |
| `secondary`, `tertiary` | small accents: dots, icons, one bar; never large areas |
| `night`, `night2`, `deep`, `on_night`, `on_night2`, `glow` | the dark "stage" (hero right side, footer) that stays dark in both themes |
| `live` | the pulsing "this is live" dot |
| `heat0`…`heat4` | contribution calendar scale |

```svg
<rect width="1000" height="300" fill="url(#paper)"/>
<text fill="{{c:ink}}">Headline</text>
<circle fill="{{c:accent_wash}}"/>
```

Text tokens pull from brand.json: `{{t:identity.name}}`, `{{t:_font.display}}`.

**Proportion rule (60/30/10)**: paper and neutrals 60%, accent family 30%,
secondary + tertiary 10%.

## 4 · Motion vocabulary

All classes are defined in `svgkit.BASE_CSS` (and included by `svg_open`). Copy
that block into a hand-drawn master.

| Class | Effect | Use on |
|---|---|---|
| `rise` + `d1`…`d6` | fade up 14px, staggered | text blocks, entrance order top → bottom |
| `pop` | scale in from 60% | chips, badges |
| `grow` | scaleX from 0 (set `transform-origin`) | rules, bars |
| `draw` | stroke draws itself | lines, signatures, charts |
| `drift`, `drift2` | 14–18 s wander | blobs, waves |
| `float` | 7 s bob | cards, illustrations |
| `spin` | 40 s rotation (set `transform-origin`) | orbits, dashed rings |
| `twinkle` | opacity pulse | sparkles |
| `live` | 2.4 s blink | status dot |

**The wrapper rule (most common bug).** A CSS animation that uses `transform`
*replaces* the element's `transform` attribute. Never put an animated class on
an element that has `transform="…"`:

```svg
<!-- wrong: the chip jumps to 0,0 while it animates -->
<g class="pop" transform="translate(300 80)">…</g>

<!-- right -->
<g class="pop"><g transform="translate(300 80)">…</g></g>
```

For scale/rotate animations add `transform-box:fill-box;transform-origin:center`
(or a pixel origin like `transform-origin:805px 148px`).

**Always end the style block with:**

```css
@media (prefers-reduced-motion: reduce){ *{animation:none !important} .draw{stroke-dashoffset:0} }
```

Entrance animations use `both`, so with motion off the final state shows.
Headless screenshots capture frame 0: take them with
`--force-prefers-reduced-motion` to see the finished card.

## 5 · Recipes

Every recipe below has a ready helper in `kit/scripts/svgkit.py`.

### Paper background

```svg
<linearGradient id="paper" x1="0" y1="0" x2=".8" y2="1">
  <stop offset="0" stop-color="{{c:surface}}"/><stop offset=".55" stop-color="{{c:bg}}"/>
  <stop offset="1" stop-color="{{c:bg2}}"/>
</linearGradient>
<clipPath id="paper-clip"><rect width="1000" height="300" rx="20"/></clipPath>
…
<g clip-path="url(#paper-clip)"><rect width="1000" height="300" fill="url(#paper)"/> … </g>
<rect x="1" y="1" width="998" height="298" rx="19" fill="none" stroke="{{c:accent}}" stroke-opacity=".18" stroke-width="2"/>
```

### Organic blob (`blob(cx, cy, r, seed)`)

Six points around a center, each pushed in or out, joined with quadratic
curves through the midpoints, so it is always smooth. Place blobs half outside the
card (cropped by the clip) so they feel like they continue beyond it.

```
        ·  ·                 the midpoints are on-curve,
     ·        ·              the points are control points:
    ·    ×     ·             no corners, ever
     ·        ·
        ·  ·
```

### Wave band (hero right side)

Four copies of the same path shifted 10–15px apart: wash → gradient ribbon →
thin paper stripe → night fill, plus one outline in `glow`. The stack reads as
depth.

```svg
<path d="M530 -40 C460 40 520 90 562 132 C636 206 558 246 526 294 H1040 V-40Z" fill="{{c:accent_wash}}"/>
<path d="M544 -40 …" fill="url(#ribbon)"/>   <!-- +14px -->
<path d="M555 -40 …" fill="{{c:surface}}"/>  <!-- +11px -->
<path d="M560 -40 …" fill="url(#night)"/>    <!-- +5px  -->
```

### Monogram with orbit

Filled circle (`night2`) + thin ring (`glow`), initials centered
(`text-anchor="middle"`, baseline at cy + size × 0.35), a dashed orbit circle
with a small planet that `spin`s around the same center, a soft radial halo
behind. Replace the initials with a logo `<image href="data:…">` if they have one.

### Sparkle (`sparkle(cx, cy, r)`)

Four-point star from four quadratic curves; `twinkle` with different delays.
Use 3–5 per card, sizes 4–9, never in a grid.

### Ticker (hero bottom band)

Draw the run of keywords once, then a second copy exactly one run-width to the
right, and animate the group by `-runWidth`: the seam is invisible.

```css
.ticker{animation:ticker 32s linear infinite}
@keyframes ticker{to{transform:translateX(-842px)}}   /* the measured run width */
```

### Window chrome (`window_chrome(x, y, w, h, title)`)

Rounded card + title bar line + three dots in accent at 100/55/28% opacity +
mono title (`handle / toolkit`). Instantly reads as "software".

### Pill / chip (`pill(x, y, label, dot=…)`)

Height 30, radius 15, padding 14, optional 4px colored dot. Width =
estimated text width + padding. Flow them in rows with 10px gaps.

### Stat card

```
┌────────────────────────────┐   294 × 96, radius 20, border in the stat color at 35%
│ ● PROFILE VIEWS            │   kicker 10px caps in the stat color
│ 18.4k      312 PEOPLE / 14D│   value 34px bold ink · mono footnote right-aligned
└────────────────────────────┘
```

### Prototype illustration (about card)

Window chrome, a sidebar of skeleton bars, a gradient "image" card with a
blob and a sparkle, two lines of skeleton text and a button. A cursor glides in
(`cursor` keyframes) and clicks (a `ripple` ring scales out). Use it as a model
for any "a thing being used" illustration.

### Icons (`icon(name, x, y, size, color)`)

Stroke icons on a 48 grid: `heart bolt layers code compass spark shield chart
users leaf palette rocket cursor book terminal globe brain camera music database
cloud game lock star`. Put one on a soft `accent_wash` circle for pillars. To add
one, draw it on a 48×48 grid with 2.6px round strokes and add it to `ICONS`.

### Daily card illustration (360 × 170 box)

Draw the *idea*, not a decoration:

1. **One concept, one sentence**: "near and big is faster to hit" (Fitts).
2. **Three shapes max** carry it: a big target, a small far target, a cursor.
3. **One motion** proves it: the cursor travels to the big one.
4. **Two labels** in 9.5px caps name the contrast: NEAR & BIG / FAR & SMALL.

```svg
<!-- art for Fitts's Law, drawn in the 360×170 box -->
<circle cx="120" cy="70" r="30" fill="{{c:accent}}" fill-opacity=".16" stroke="{{c:accent}}" stroke-width="2"/>
<circle cx="290" cy="56" r="9" fill="none" stroke="{{c:ink3}}" stroke-width="1.8"/>
<path d="M40 136 L108 80" stroke="{{c:accent}}" stroke-dasharray="4 5" opacity=".6"/>
<g class="float"><path transform="translate(30 128)" d="M0 0v22l5.5-6.5 5.5 12 5-2.4-5.5-12h7.5z" fill="{{c:ink}}"/></g>
<text x="120" y="122" font-size="9.5" letter-spacing="1.4" text-anchor="middle" fill="{{c:accent}}">NEAR &amp; BIG</text>
<text x="290" y="84" font-size="9.5" letter-spacing="1.4" text-anchor="middle" fill="{{c:ink3}}">FAR &amp; SMALL</text>
```

Store it as the item's `art` string in `data/daily.json` (escape quotes as `\"`).
Items without `art` get the default framed icon illustration.

## 6 · Card recipes by section

| Card | Layout | Art idea that adds personality |
|---|---|---|
| **Hero** 1000×340 | text left (x 40–520), stage right, ticker band 46px | monogram/logo; or a terminal typing their intro (`examples/hero-terminal.svg`); a canvas of shapes; a circuit; a game HUD |
| **About** | headline + body left, illustration right, 3 floating chips | product prototype; notebook sketch; architecture boxes and arrows; a camera frame |
| **Stack** | window chrome, group label column (190px), chip rows | a group icon per row; the window title as `handle / toolkit` |
| **Pillars** | 3 columns, transparent background (blends into GitHub) | icon on wash circle, mono index `01`, colored rule |
| **Daily** | text left, illustration box right, folded corner | the concept diagram of the day |
| **Activity** | 3 stat cards, 52-week calendar, language bar | live dot + "updated" timestamp |
| **Footer** | night stage, centered CTA, link pills | waves in corners, sparkles, orbit rings |
| **Projects** *(hand-drawn)* | 2–3 cards 300 wide: title, one line, tech pills, a tiny screenshot as `data:` WebP | browser frame around the screenshot |
| **Timeline** *(hand-drawn)* | horizontal line, 4–6 milestones, year in mono | `draw` animation along the line |
| **Currently** *(hand-drawn)* | three tiles: building / learning / reading | progress bars with `grow` |

## 7 · Hand-drawn master checklist

Save as `assets/src/<name>.svg`; `build.py` renders it in both themes and it
overrides the generator with the same name. Add it to `sections` in brand.json.

- [ ] `<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="H" viewBox="0 0 1000 H" role="img" aria-label="…">` and a `<title>`
- [ ] colors only as `{{c:role}}`; text values may be literal or `{{t:…}}`
- [ ] `font-family="{{t:_font.body}}"` / `{{t:_font.display}}` / `{{t:_font.mono}}`
- [ ] everything inside a rounded clip path; frame stroke on top
- [ ] motion classes on wrappers, never on transformed elements
- [ ] reduced-motion block present
- [ ] ids unique within the file (gradients, clips)
- [ ] `python scripts/check.py` passes; preview checked in both themes

## 8 · Common problems

| Symptom | Fix |
|---|---|
| Card is blank in a screenshot | entrance animation frame 0: use `--force-prefers-reduced-motion` |
| Element jumps to the top-left while animating | wrapper rule (section 4) |
| Text runs out of the card | shorten copy, or lower the size with `fit_size`; long names shrink automatically in the hero |
| Looks right locally, old on GitHub | image cache: hard refresh, or wait a few minutes |
| Dark version has a light box | a raw hex in the master: `check.py` lists it |
| Fonts look different on GitHub | the viewer lacks the font; the stack falls back. Test with Arial |
| The ticker shows a gap | the copy offset must equal the animated distance (both = run width) |
