# Reading a reference

People bring one of four things. Extract the same five outputs from any of them:

| Output | What to capture |
|---|---|
| **Palette** | 1 accent, 1–2 supporting colors, light or dark leaning |
| **Shape language** | round / sharp, organic / geometric, flat / layered, dense / airy |
| **Type mood** | geometric sans, humanist, grotesk, mono, serif display |
| **Voice** | 3 adjectives + 1 real line of their copy you can echo |
| **Facts** | name, role, location, services, stack, links (only what is stated) |

Write them as a short "reference read" and show it to the person before using it.

---

## A reference image (screenshot, moodboard, logo, another profile)

1. Look at the image (the Read tool shows images). Describe the composition
   in one line: what dominates, where the weight sits, what moves the eye.
2. **Palette**: name the dominant non-neutral color, the supporting ones and the
   neutrals. Estimate hex values; when exactness matters and Pillow is available:

   ```python
   # python -I quantize.py image.png
   import sys
   from PIL import Image
   im = Image.open(sys.argv[1]).convert("RGB").resize((200, 200))
   q = im.quantize(colors=8, method=Image.Quantize.MEDIANCUT)
   pal = q.getpalette()[:24]
   counts = sorted(q.getcolors(), reverse=True)
   for n, i in counts:
       r, g, b = pal[i * 3:i * 3 + 3]
       print(f"#{r:02x}{g:02x}{b:02x}  {n / 400:.1f}%")
   ```

   Skip near-white and near-black for the accent; prefer the most saturated
   color with meaningful area.
3. **Shapes**: map what you see to recipes in `svg-cookbook.md`
   (blobs and waves → organic hero; grids and rules → editorial; neon lines on
   black → terminal/circuit; paper textures → notebook).
4. **If it is someone else's profile or brand**: take the *qualities* (energy,
   density, color temperature), never copy their layout, art, logo or copy.
   Say so to the person in one line.

## A portfolio URL

Fetch the page (WebFetch or the web-fetch agent; `curl -sL` as a fallback).
Look for, in order:

- `<meta name="theme-color">`, CSS custom properties (`--primary`, `--accent`,
  `--brand`), Tailwind config colors, the most frequent saturated hex in the CSS.
- Fonts: `<link href="fonts.googleapis.com…">`, `font-family` declarations
  (SVG cannot load web fonts, so map them to the closest system stack:
  geometric → Segoe UI / SF Pro / Helvetica; mono → SFMono / Consolas).
- `og:title`, `og:description`, `<h1>`, hero copy, about section: role,
  promise, voice.
- Services, case studies, clients (only use names the page states publicly).
- Logo / favicon: if they want it in the hero, ask for an SVG or a PNG; embed as
  a `data:` URI (keep it under ~40 KB; `<image href="data:image/png;base64,…">`).

Fetching is for the person's own site, with their consent. Never fetch
private pages or log in anywhere.

## An existing README

Keep what is personal (bio lines, links, projects, jokes that are *theirs*);
drop third-party stat cards and badge walls, the new activity panel replaces
them. Note any visitor counters they love; profile views in the panel replace
them with real traffic data.

## Only a GitHub username

Use the API data: bio → voice and role; blog → portfolio (go to the section
above); top languages and topics of their repositories → niche and stack;
pinned repositories → candidates for a "featured projects" card.

---

## From reference to brand.json

```jsonc
"identity": { "name": "...", "role": "...", "tagline": "<their promise, ≤ 90 chars>" },
"tone": "<3 adjectives>",
"fonts": { "display": "<system stack closest to their display font>" },
// then: python scripts/palette.py "<accent>" --secondary "<…>" --tertiary "<…>" --write
```

If the reference is strongly dark (black backgrounds, neon), keep the generated
dark theme as the "hero" moment and make the light theme a calm paper version
of the same idea; both must still feel like the same brand.
