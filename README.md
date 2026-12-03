<p align="right"><strong>English</strong> · <a href="./README.pt-BR.md">Português</a></p>

<h1 align="center">Profile README Studio</h1>

<p align="center">
  <strong>An AI agent skill that designs and builds a GitHub profile README made to measure for <em>you</em>.</strong><br/>
  Custom animated SVG cards · your own art direction · light and dark themes · a daily card for your niche · a live activity panel · zero third-party services.
</p>

<p align="center">
  <a href="#four-people-four-profiles">Examples</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#github-setup">GitHub setup</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#contributing">Contributing</a>
</p>

<p align="center">
  <a href="./LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-0f766e" /></a>
  <img alt="Python 3.10+ standard library only" src="https://img.shields.io/badge/python-3.10%2B%20·%20stdlib%20only-c2410c" />
  <img alt="Works with Claude Code and other agents that load skills" src="https://img.shields.io/badge/agent%20skill-Claude%20Code-7c3aed" />
</p>

---

Most profile READMEs are a wall of badges and borrowed stat cards. This skill
turns your agent into a brand designer and front-end engineer that
**interviews you, reads your portfolio or a reference image, picks or invents
an art direction for you and draws only the cards that serve your goal**,
in your colors, your tone and your language. Then it wires up the GitHub
Action that keeps them fresh every morning.

No two profiles come out the same. Everything is yours: plain SVG files and
small standard-library Python scripts committed to your own profile
repository.

## Four people, four profiles

These are fictional developers built with the skill. Different goals, niches
and personalities lead to a different look, a different set of cards and a
different daily card. *(Activity numbers are sample data.)*

### Ava · product engineer · direction `soft` · goal: get hired

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ava/hero-dark.svg" />
  <img src="./docs/demo/ava/hero.svg" alt="Ava Moreno's hero: soft gradient paper with blobs, her name and role, and floating cards with her status and what she is working on" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ava/daily-dark.svg" />
  <img src="./docs/demo/ava/daily.svg" alt="Ava's daily card: Design principle of the day, Law of Proximity, with an illustration" width="100%" />
</picture>

### Kai · site reliability engineer · direction `terminal` · goal: a senior SRE role

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/kai/hero-dark.svg" />
  <img src="./docs/demo/kai/hero.svg" alt="Kai Okafor's hero: dot grid, monospace type and a terminal window typing his introduction" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/kai/daily-dark.svg" />
  <img src="./docs/demo/kai/daily.svg" alt="Kai's daily card: HTTP status of the day, 429 Too Many Requests, with the RFC reference" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/kai/telemetry-dark.svg" />
  <img src="./docs/demo/kai/telemetry.svg" alt="Kai's activity panel with sample data: contributions, stars, followers, a contribution calendar and a language mix bar" width="100%" />
</picture>

### Lena · indie game developer · direction `poster` · goal: wishlists for her game

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/lena/hero-dark.svg" />
  <img src="./docs/demo/lena/hero.svg" alt="Lena Park's hero: huge stacked uppercase name, bold flat shapes with ink outlines and a dark marquee of skills" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/lena/daily-dark.svg" />
  <img src="./docs/demo/lena/daily.svg" alt="Lena's daily card: Game-feel trick of the day, Coyote time" width="100%" />
</picture>

### Ravi · data journalist · direction `editorial` · goal: collaborations with newsrooms

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ravi/hero-dark.svg" />
  <img src="./docs/demo/ravi/hero.svg" alt="Ravi Menon's hero: a magazine cover with a huge serif name, an accent full stop and three columns of facts" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ravi/pillars-dark.svg" />
  <img src="./docs/demo/ravi/pillars.svg" alt="Ravi's principles card: show the uncertainty, readable first, open methods" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ravi/footer-dark.svg" />
  <img src="./docs/demo/ravi/footer.svg" alt="Ravi's footer: Have a dataset that deserves a story? with contact links" width="100%" />
</picture>

Rebuild them with `python docs/build_demos.py`; each persona is a small JSON file in [`docs/personas/`](./docs/personas).

## What you get

- **An art direction made for you.** Four built-in directions (`soft`, `editorial`, `terminal`, `poster`) as starting points, and recipes to invent others (blueprint, notebook, pixel, aurora glass, Swiss grid, circuit…). See [art directions](./skills/profile-readme-studio/references/art-directions.md).
- **Only the cards you need.** One card can be enough, nine can be right: hero, about, stack, principles, projects, services, timeline, daily card, activity, footer, or something drawn just for you.
- **Light and dark** versions of every card, following the viewer's GitHub theme.
- **A card that changes every day**, matched to your niche: UX laws, CSS properties, HTTP status codes, OWASP risks, ML concepts, game-feel tricks, chart types… The skill proposes three ideas, writes 30+ accurate items and can draw a small diagram for each.
- **A live activity panel** from the GitHub API: profile views (with history beyond GitHub's 14 days), contributions including private work, followers or stars, the 52-week calendar, streaks and your real language mix.
- **Step-by-step GitHub setup**: profile repository, workflow permissions, personal token, private contributions and the first run.

## Quick start

### Before you start

- A GitHub account.
- An AI agent that loads skills: [Claude Code](https://docs.claude.com/en/docs/claude-code/overview), Claude.ai or any agent that reads skills from a folder.
- Python 3.10 or newer and Git, to build and check the cards locally. Nothing to install from pip.
- Optional: the [GitHub CLI](https://cli.github.com) (`gh`), which speeds up gathering your data and publishing.

### 1 · Install the skill

**Claude Code**, from the plugin marketplace:

```text
/plugin marketplace add emillybudri/profile-readme-studio
/plugin install profile-readme-studio@profile-readme-studio
```

**Any agent that loads skills from a folder:**

```bash
git clone https://github.com/emillybudri/profile-readme-studio
cp -r profile-readme-studio/skills/profile-readme-studio ~/.claude/skills/
```

**Claude.ai:** zip the `skills/profile-readme-studio` folder and upload it as a custom skill.

### 2 · Ask

> Build my GitHub profile README. My username is `octocat`.

> Redesign my profile to match my portfolio: https://example.dev, playful tone, in Portuguese.

> Here is a screenshot of a style I love. Make my README feel like this, with a daily card about Rust.

> Add a "CSS property of the day" card to my profile and set up the token for profile views.

### 3 · Answer one round of questions

Every question comes with ready options and a recommendation made for you,
so you can skip any of them:

| Question | Example options |
|---|---|
| **Goal** | get hired · freelance clients · stars on your project · followers · show your journey |
| **Tone of voice** | warm · technical and precise · playful · minimal (with a sample line written for you) |
| **Look** | two or three art directions that fit you, or a reference of your own |
| **Colors** | taken from your portfolio, a curated palette or your own hex |
| **Cards** | the set recommended for your goal, plus the optional ones |
| **Interactive pieces** | daily card (three ideas from your niche), activity panel, both or neither |
| **Motion and language** | calm, lively or still · any language |

### 4 · Approve the brief, check the preview and ship

The skill sums everything up in a short brief, builds the cards, opens a light
and dark preview, fixes what needs fixing and only pushes to your repository
with your permission.

## How it works

```
1  Gather      reads your GitHub profile, current README, top languages,
               and your portfolio URL or reference image if you give one
2  Interview   one round: goal, tone, look, colors, cards, daily card, motion, language
               (every question has a recommended default tailored to you)
3  Brief       a short creative brief you approve: direction, palette, the card plan
4  Build       fills brand.json, derives an accessible palette, writes the daily items,
               draws the cards the kit does not generate and a signature card for you, renders and screenshots a preview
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
│  ├─ theme.py                  theme engine: one master in, light and dark SVGs out
│  ├─ daily.py · telemetry.py   the dynamic cards
│  └─ check.py                  quality gate: XML, contrast tokens, motion safety, alt text
├─ .github/workflows/profile.yml   refreshes the daily card and stats every morning
└─ .gitignore                   keeps preview.html and the Python cache out of git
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

## GitHub setup

The skill walks you through every step, but here is the short version:

1. **Create the profile repository**: public, with the same name as your username (`octocat/octocat`).
2. **Let the workflow write**: *Settings → Actions → General → Workflow permissions → Read and write permissions*.
3. **Optional, personal token** (5 minutes): adds profile views and private contributions. It lives only in your repository's secrets.
4. **Optional, private contributions**: on your profile, *Contribution settings → Private contributions*.
5. **First run**: *Actions → Profile refresh → Run workflow*. After that it runs on its own every morning.

The full guide, with a table that explains every error message, is in
[github-setup.md](./skills/profile-readme-studio/references/github-setup.md).

## Design principles

- **Made to measure.** The look and the set of cards come from your goal, personality and references, never from a template.
- **Your voice, your facts.** The skill never invents employers, numbers or projects.
- **One visual language.** Same canvas, radius, type scale, palette roles and motion on every card.
- **Accessible by default.** AA contrast in both themes, real alt text, text links, `prefers-reduced-motion` respected.
- **Honest numbers.** The bot's daily commit never counts toward your contributions.
- **Owned, not rented.** Standard-library Python and static SVG. Fork it, change it, keep it forever.

## Use the kit without an agent

```bash
cp -r skills/profile-readme-studio/kit/. ~/code/<you>/      # your profile repo
cd ~/code/<you>
python scripts/palette.py "#0f766e" --write                  # your color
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
<summary><strong>Will my profile look like someone else's?</strong></summary>

No. The skill picks the art direction, cards, copy and daily card from you, and
has a rule never to reproduce anyone else's identity, including the examples here.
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
