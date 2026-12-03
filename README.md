<a href="#quick-start">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/hero-dark.svg" />
  <img src="./docs/demo/hero.svg" alt="Sample profile made with Profile README Studio: an animated hero card with a name, role, tagline, monogram and a scrolling ticker of skills" width="100%" />
</picture>
</a>

<h1 align="center">Profile README Studio</h1>

<p align="center">
  <strong>An AI agent skill that designs and builds a GitHub profile README that looks like <em>you</em>.</strong><br/>
  Custom animated SVG cards · light and dark themes · a daily card for your niche · a live activity panel · zero third-party services.
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="./skills/profile-readme-studio/references/svg-cookbook.md">SVG cookbook</a> ·
  <a href="#contributing">Contributing</a>
</p>

<p align="center">
  <a href="./LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-4f46e5" /></a>
  <img alt="Python 3.9+ standard library only" src="https://img.shields.io/badge/python-3.9%2B%20·%20stdlib%20only-0891b2" />
  <img alt="Works with Claude Code and other agents that load skills" src="https://img.shields.io/badge/agent%20skill-Claude%20Code-e11d48" />
</p>

---

Most profile READMEs are a wall of badges and borrowed stat cards. This skill
turns your agent into a brand designer and front-end engineer that
**interviews you, reads your portfolio or a reference image, and draws a
coherent set of SVG cards** in your colors, your tone and your language,
then wires up the GitHub Action that keeps them fresh every morning.

Everything is yours: plain SVG files and small standard-library Python
scripts committed to your own profile repository. No external card service
to go down, rate-limit you or change its look.

## What you get

Every card ships in a light and a dark version that follows the viewer's GitHub theme.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/about-dark.svg" />
  <img src="./docs/demo/about.svg" alt="About card: kicker, a headline with a highlighted phrase, a short bio and an animated product prototype illustration with a cursor clicking a button" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/stack-dark.svg" />
  <img src="./docs/demo/stack.svg" alt="Stack card: an app window listing tools grouped by Design, Front-end and Platform, each as a pill with a colored dot" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/pillars-dark.svg" />
  <img src="./docs/demo/pillars.svg" alt="Principles card: three columns with an icon, an index number, a title and two lines of text" width="100%" />
</picture>

**A card that changes every day**, matched to your niche: UX laws, CSS
properties, HTTP status codes, OWASP risks, ML concepts, game-feel tricks,
algorithms… The skill proposes three ideas that fit you, writes 30+ accurate
items and can draw a small diagram for each one.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/daily-dark.svg" />
  <img src="./docs/demo/daily.svg" alt="Daily card: Design principle of the day, Law of Proximity, with an explanation, a source and an illustration" width="100%" />
</picture>

**A live activity panel** drawn from the GitHub API: profile views (with
history beyond GitHub's 14-day window), contributions including private work,
followers or stars, the 52-week calendar, streaks and your real language mix.
*(Shown here with sample data.)*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/telemetry-dark.svg" />
  <img src="./docs/demo/telemetry.svg" alt="Activity panel with sample data: profile views, contributions and followers cards, a contribution calendar, current and best streak, and a language mix bar" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/footer-dark.svg" />
  <img src="./docs/demo/footer.svg" alt="Footer card: a call to action headline with contact links on a dark stage with flowing shapes" width="100%" />
</picture>

## Quick start

### Claude Code (plugin marketplace)

```text
/plugin marketplace add emillybudri/profile-readme-studio
/plugin install profile-readme-studio@profile-readme-studio
```

### Any agent that loads skills from a folder

```bash
git clone https://github.com/emillybudri/profile-readme-studio
cp -r profile-readme-studio/skills/profile-readme-studio ~/.claude/skills/
```

For Claude.ai, zip the `skills/profile-readme-studio` folder and upload it as a custom skill.

### Then just ask

> Build my GitHub profile README. My username is `octocat`.

> Redesign my profile to match my portfolio: https://example.dev, playful tone, in Portuguese.

> Here is a screenshot of a style I love. Make my README feel like this, with a daily card about Rust.

> Add a "CSS property of the day" card to my profile and set up the token for profile views.

## How it works

```
1  Gather      reads your GitHub profile, current README, top languages,
               and your portfolio URL or reference image if you give one
2  Interview   one round: tone, colors, sections, daily card idea, motion, language
               (every question has a recommended default)
3  Brief       a 6-line creative brief you approve
4  Build       fills brand.json, derives an accessible palette, writes the daily items,
               draws at least one hand-made card, renders and screenshots a preview
5  Ship        guides you through the repo, workflow permissions, personal token,
               private contributions and the first run, step by step
```

### The kit that lands in your profile repository

```
<you>/<you>
├─ README.md                    generated from brand.json (or hand-edited)
├─ brand.json                   identity, copy, palette, sections: the single source of truth
├─ data/daily.json              the daily card items
├─ assets/                      hero.svg, hero-dark.svg, … (generated)
│  └─ src/                      your hand-drawn masters (override any generator)
├─ scripts/
│  ├─ palette.py                one hex in → full light + dark palette, WCAG AA enforced
│  ├─ build.py                  renders every card in both themes (+ README, + preview.html)
│  ├─ sections.py · svgkit.py   generators and drawing helpers (blobs, waves, icons, pills…)
│  ├─ daily.py · telemetry.py   the dynamic cards
│  └─ check.py                  quality gate: XML, contrast tokens, motion safety, alt text
└─ .github/workflows/profile.yml   refreshes the daily card and stats every morning
```

### Light and dark from one master

Masters never contain hex colors, only roles like `{{c:accent}}` or
`{{c:ink2}}`. The theme engine renders each master twice:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <img src="./assets/hero.svg" alt="…" width="100%" />
</picture>
```

### Learn to draw your own cards

The [SVG cookbook](./skills/profile-readme-studio/references/svg-cookbook.md)
explains what GitHub's image sandbox allows, the anatomy and type scale of a
card, the color roles, the motion vocabulary (and the one bug everyone hits),
and recipes for every shape. Here they are, rendered:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./skills/profile-readme-studio/examples/rendered/assets/gallery-dark.svg" />
  <img src="./skills/profile-readme-studio/examples/rendered/assets/gallery.svg" alt="Recipe gallery: organic blob, layered wave band, monogram with orbit, pills, window chrome, stat card, 24 stroke icons and the motion classes" width="100%" />
</picture>

A hand-drawn example: a terminal hero that types its introduction, for
back-end, infra and security profiles
([source](./skills/profile-readme-studio/examples/hero-terminal.svg)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./skills/profile-readme-studio/examples/rendered/assets/hero-terminal-dark.svg" />
  <img src="./skills/profile-readme-studio/examples/rendered/assets/hero-terminal.svg" alt="Terminal hero example: name and role on a grid background, a terminal window typing whoami, the stack and a call to action" width="100%" />
</picture>

## Design principles

- **Your voice, your facts.** The skill never invents employers, numbers or projects.
- **One visual language.** Same canvas, radius, type scale, palette roles and motion on every card.
- **Accessible by default.** AA contrast in both themes, real alt text, text links, `prefers-reduced-motion` respected.
- **Honest numbers.** The bot's daily commit never counts toward your contributions.
- **Owned, not rented.** Standard-library Python and static SVG. Fork it, change it, keep it forever.

## Use the kit without an agent

```bash
cp -r skills/profile-readme-studio/kit/. ~/code/<you>/      # your profile repo
cd ~/code/<you>
python scripts/palette.py "#4f46e5" --write                  # your color
# edit brand.json and data/daily.json
python scripts/build.py --demo --readme --preview            # open preview.html
python scripts/check.py
```

Then follow [GitHub setup](./skills/profile-readme-studio/references/github-setup.md).

## FAQ

<details>
<summary><strong>Do the animations work on GitHub?</strong></summary>

Yes. GitHub renders SVGs through <code>&lt;img&gt;</code>, which runs CSS animations but not
JavaScript. Every card also stops moving for visitors who prefer reduced motion.
</details>

<details>
<summary><strong>Why not use an existing stats card service?</strong></summary>

They are great, but they look the same on every profile, can be rate-limited or go
offline, and cannot match your palette in both themes. Here the panel is drawn by
your own workflow, in your own design.
</details>

<details>
<summary><strong>Do I need a token?</strong></summary>

No. Without one you get public contributions, followers, stars and the language mix.
A personal token (5 minutes, guided) adds profile views and private contributions.
It lives only in your repository's secrets.
</details>

<details>
<summary><strong>Can I use my own fonts?</strong></summary>

SVGs inside <code>&lt;img&gt;</code> cannot load web fonts, so cards use system font stacks you
can set in <code>brand.json</code>. For a logo or a signature, embed it as an image or convert
the lettering to paths.
</details>

<details>
<summary><strong>Which languages are supported?</strong></summary>

Any. Copy, alt text, month and weekday names and every panel label are configurable.
</details>

## Contributing

New recipes, daily-card niches, palettes, hand-drawn examples and
translations of the labels are very welcome. Read
[CONTRIBUTING.md](./CONTRIBUTING.md) to get started.

## Credits

Created by [Emilly Budri](https://github.com/emillybudri), extracted from the
system behind her own profile and generalized so every developer can have one
that reflects their personality. Released under the [MIT License](./LICENSE).
