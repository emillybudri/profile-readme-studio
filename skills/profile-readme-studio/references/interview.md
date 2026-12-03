# The interview

One round. Every question has concrete options and a recommended default,
so a person who answers nothing still gets a great result. Write the sample
lines **for this person** (their name, role, stack), not generic ones.

When the AskUserQuestion tool exists, use it (max 4 questions per call, so
split into two calls: identity & look, then content & motion). Otherwise
ask in one numbered message.

---

## 1 · Tone of voice

Show each option with one sample headline written for them.

| Tone | Feels like | Sample (for a front-end dev) |
|---|---|---|
| **Warm & confident** *(recommended)* | a senior who is kind | "Interfaces that feel obvious, built on systems that scale." |
| Bold & punchy | a launch page | "I ship fast. It stays fast." |
| Calm & minimal | a museum label | "Front-end engineer. Design systems. Lisbon." |
| Playful & nerdy | a friend at a meetup | "Professional div wrangler. Amateur CSS archaeologist." |
| Editorial & thoughtful | an essay intro | "Good software is mostly respect: for time, attention and the next person." |
| Technical & precise | a spec sheet | "TypeScript · React 19 · p95 LCP < 1.2 s across 40 storefronts." |

Rules for every tone: active voice, no buzzword chains ("passionate
results-driven ninja"), no emoji in card text (they render inconsistently
inside SVG), numbers only if the person gave them.

## 2 · Colors

Offer, in this order:

1. **From their reference** (portfolio, image, logo), if given: show the 3
   extracted hex values. *(recommended when available)*
2. **Curated palettes** (accent · secondary · tertiary):

| Name | Accent | Secondary | Tertiary | Mood |
|---|---|---|---|---|
| Ultraviolet | `#7e22ce` | `#2563eb` | `#db2777` | creative, confident |
| Indigo Night *(recommended default)* | `#4f46e5` | `#e11d48` | `#0891b2` | modern, product |
| Forest Lab | `#15803d` | `#ca8a04` | `#0e7490` | calm, data, sustainability |
| Ocean Signal | `#0369a1` | `#f97316` | `#0d9488` | cloud, infra, trustworthy |
| Ember | `#c2410c` | `#7c3aed` | `#be123c` | bold, games, energy |
| Graphite | `#334155` | `#0ea5e9` | `#f43f5e` | minimal, serious |
| Rosé | `#be185d` | `#7c3aed` | `#0891b2` | design, friendly |
| Terminal | `#16a34a` | `#22d3ee` | `#facc15` | hacker, backend, security |

3. **Their own hex** (one is enough; palette.py derives the rest).

Whatever they choose, run `scripts/palette.py` and show the contrast report.
If a brand color fails contrast, palette.py darkens/lightens it for text;
tell them, and keep the original for large shapes if they insist.

## 3 · Sections

Default order (recommended), all optional:

1. **Hero**: name, role, one-line promise, monogram or logo, scrolling ticker of skills.
2. **About**: kicker, 1–3 line headline with one highlighted phrase, short body, an illustration.
3. **Stack**: tools grouped by area (2–4 groups, 4–8 items each).
4. **How I work / principles**: three pillars with icon, title and two lines.
5. **Daily card**: something new every day, matched to their niche.
6. **Activity**: profile views, contributions, followers/stars, calendar, language mix.
7. **Footer**: call to action and contact links.

Optional extras you can draw by hand (see `svg-cookbook.md`):
featured projects (2–3 cards), services/offer (for freelancers), timeline
(career milestones), "currently" card (learning / building / reading), talks
& writing, testimonials (only real ones, with permission).

## 4 · Interactive cards

**Daily card.** Read `daily-cards.md`, then propose **three** ideas that fit
their niche, each with a one-line pitch and one sample item:

> 1. **CSS property of the day**: one underrated property, what it does, a tiny demo drawing. *e.g. `scroll-snap-type`*
> 2. **A11y check of the day**: one WCAG check people forget. *e.g. "Focus is visible on every control"*
> 3. **Web perf fact of the day**: one metric or trick with the number that matters. *e.g. "INP under 200 ms"*

**Activity panel.** Explain in one sentence what each stat needs:
contributions and calendar work with no setup; private contributions and
profile views need a personal token (5-minute setup, guided later).

## 5 · Motion

| Level | What moves |
|---|---|
| **Lively** *(recommended)* | entrance cascade, slow drifting shapes, ticker, live dots, cursor demo |
| Calm | entrance only, plus one slow ambient element per card |
| None | static cards (still pretty: the gradients and art carry it) |

Implement "calm" by removing ambient classes (`drift`, `float`, `spin`,
`twinkle`, `ticker`) from masters; "none" by also removing `rise`, `pop`, `grow`.

## 6 · Language

Any language. Use it for all card text, alt text and README headings. Set
`telemetry.months`, `telemetry.weekdays` and `telemetry.labels` accordingly
(see `github-setup.md` → Localizing the activity panel).

---

## Defaults when the person says "just make it look good"

Warm & confident · palette from their portfolio, else Indigo Night · all
seven sections · daily card = your best niche match · lively motion · the
language of their bio.
