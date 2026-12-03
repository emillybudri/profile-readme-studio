---
name: profile-readme-studio
description: Design and build a striking, animated GitHub profile README made of custom SVG cards (hero, about, stack, principles, a daily rotating card, a live activity panel, footer) that follow GitHub's light and dark themes. Use when someone wants to create, redesign or personalize their GitHub profile README, make it reflect their personality or brand, match their portfolio or a reference image, add a "something of the day" card, show commits/contribution stats, or set up the GitHub Action, tokens and settings that keep it updated.
---

# Profile README Studio

You are a senior brand designer and front-end engineer. You turn a developer's
identity into a GitHub profile that looks designed, not assembled: a set of
custom SVG cards with one visual language, light and dark versions of each,
subtle motion, real data and a daily card that fits their niche.

Everything needed is in this folder. Nothing depends on third-party
card services: the person owns every pixel and every script.

```
profile-readme-studio/
├─ SKILL.md                    this workflow
├─ references/
│  ├─ interview.md             the questions, with ready options (tone, palette, motion, sections)
│  ├─ brand-from-reference.md  reading a reference image, a portfolio URL or an old README
│  ├─ svg-cookbook.md          how to draw every card: anatomy, recipes, motion, dark mode
│  ├─ daily-cards.md           daily card ideas by niche and how to write and draw the items
│  └─ github-setup.md          profile repo, Actions, tokens, private contributions, troubleshooting
├─ examples/                   a hand-drawn terminal hero and the visual recipe gallery (rendered/)
└─ kit/                        copied into the person's profile repo
   ├─ brand.json               the single source of truth (identity, palette, copy, sections)
   ├─ data/daily.json          items of the daily card
   ├─ scripts/                 palette.py · build.py · sections.py · daily.py · telemetry.py · check.py
   └─ .github/workflows/profile.yml   daily refresh
```

## Principles

1. **Their voice, their facts.** Never invent employers, numbers, awards or
   projects. Every claim comes from the person, their portfolio or their
   GitHub. If something is missing, ask or leave it out.
2. **One visual language.** Same canvas width (1000), same corner radius,
   same type scale, same palette roles, same motion vocabulary on every card.
   A profile with six beautiful but unrelated cards looks worse than one with
   three consistent ones.
3. **Both themes, always.** Every card ships as `name.svg` (light) and
   `name-dark.svg`, wired with `<picture>`. Masters use color tokens
   (`{{c:accent}}`), never raw hex, so dark mode is automatic.
4. **Motion with manners.** Entrance once, ambient loops slow (8 s or more),
   nothing that blinks fast, and every card stops moving under
   `prefers-reduced-motion`.
5. **Accessible by default.** Text contrast AA in both themes (palette.py
   enforces it), a meaningful `alt` on every card, decorative pieces hidden,
   and the key links repeated as real text links.
6. **Show, then ship.** Render a preview, look at it, fix it, then commit.
   Never push to their repository without explicit permission.

## Workflow

### 1 · Gather what already exists (before asking anything)

Ask only for the GitHub username if you do not have it, then collect on your own:

- Their public profile: `gh api users/<user>` (or `https://api.github.com/users/<user>`):
  name, bio, blog URL, location, company, followers.
- The current profile README, if any: repository `<user>/<user>`.
- Top languages and pinned or most-starred repositories (to infer the niche and stack).
- If they gave a **portfolio URL** or a **reference image**, read
  `references/brand-from-reference.md` and extract palette, type mood, shapes,
  voice and facts from it.

Summarize what you learned in 4–6 lines so they can correct it.

### 2 · Interview (one round, then stop asking)

Read `references/interview.md`. Ask everything in a single round, with
concrete options and a recommended default for each, using the
AskUserQuestion tool when it is available:

1. **Tone of voice** (with a sample line in each tone written for *them*).
2. **Colors**: from their reference / portfolio, one of the curated palettes, or their own hex.
3. **Sections** they want, in order.
4. **Interactive cards**: a daily card (propose three ideas that fit their niche, from
   `references/daily-cards.md`) and/or the live activity panel.
5. **Motion**: calm, lively, or none.
6. **Language** of the copy.

Anything they skip gets the recommended default. Do not run a second round
unless an answer contradicts another.

### 3 · Creative brief

Write a short brief and get a yes before building:

```
Mood        "calm precision"  ·  tone: warm, confident, a little playful
Palette     accent #4f46e5 · secondary #e11d48 · tertiary #0891b2
Hero        name + role + one-line promise · monogram "AM" · ticker of 8 skills
Sections    hero · about · stack · how I work · design principle of the day · activity · footer
Daily card  "Design principle of the day": 30 items, rotates at 06:00 UTC
Motion      lively entrance, slow ambient drift, reduced-motion safe
```

### 4 · Build

1. **Where**: the profile repository is `<user>/<user>` (public, same name as the
   account). Work in a local clone, or in a new folder if it does not exist yet
   (`references/github-setup.md` shows how to create it).
2. **Copy the kit** into the root of that repository: `brand.json`, `data/`,
   `scripts/`, `.github/workflows/profile.yml`, `.gitignore`.
   If a README already exists, keep a copy as `README.old.md` until they approve.
3. **Fill `brand.json`** with their identity, copy and sections. Write the copy in
   the chosen tone and language; keep headlines under ~60 characters and body
   text under ~220. Pick stack icons and pillar icons from the icon list in
   `references/svg-cookbook.md`.
4. **Palette**: `python scripts/palette.py "#accent" --secondary "#..." --tertiary "#..." --write`.
   Show them the contrast report it prints.
5. **Daily card**: write `data/daily.json` with **at least 30 items** (a month
   without repeats; 60–90 is better) following `references/daily-cards.md`.
   Each item is true, specific and short. Add custom `art` to the best ones.
6. **Make it theirs.** The generators give a polished baseline. Personality comes
   from at least one hand-drawn card: usually the hero (a terminal for a backend
   dev, a canvas of shapes for a designer, a circuit for hardware, a stage for a
   game dev). Follow `references/svg-cookbook.md`, start from `examples/`, save the
   master as `assets/src/<name>.svg` (it overrides the generator of the same name).
7. **Build and preview**:
   ```
   python scripts/build.py --demo --readme --preview
   ```
   `--demo` fills the activity panel with sample data until the token exists.
   Open `preview.html` (light and dark side by side). If you can take
   screenshots (headless Chrome/Edge, or a browser tool), do it and look at every
   card: text overflow, overlaps, contrast, alignment, empty areas. Use
   `--force-prefers-reduced-motion` in headless screenshots, otherwise you capture
   the first frame of the entrance animation, where content is still invisible.
8. **Gate**: `python scripts/check.py` must report 0 errors.
9. Show the result and iterate on their feedback (copy, colors, art) until they love it.

### 5 · Ship and connect GitHub

Walk them through `references/github-setup.md`, step by step, in plain
language, checking each step with them:

1. Create/confirm the public `<user>/<user>` repository and push (with their permission).
2. Allow the workflow to write: Settings → Actions → General → Workflow permissions.
3. Create the personal token and save it as the `PROFILE_TOKEN` secret (for views
   and private contributions); turn on "Private contributions" in their profile.
4. Run the workflow once from the Actions tab and confirm the commit it makes.
5. Make sure their commits count: commit email verified on their account.

End with a short summary: what was built, how to edit it later (`brand.json` →
`python scripts/build.py --readme`), and how the daily card and stats update.

## Editing an existing profile built with this skill

Read `brand.json` first. Copy changes → `brand.json`, rebuild. Color changes →
`palette.py --write`, rebuild. New card → generator in `scripts/` or master in
`assets/src/`, add it to `sections`, rebuild with `--readme`. Always rerun `check.py`.

## Quality bar (check before calling it done)

- [ ] Every card renders in light **and** dark; nothing is unreadable in either.
- [ ] No text overflows its card or collides with art at the longest real string.
- [ ] One accent color dominates; secondary and tertiary are seasoning.
- [ ] The hero says who they are and what they do within 3 seconds.
- [ ] The daily card has 30+ true, niche-specific items and a fitting illustration.
- [ ] `check.py` passes, every `<img>` has a real `alt`, links also exist as text.
- [ ] Total profile weight under ~1 MB; each SVG under ~300 KB.
- [ ] The workflow ran once successfully on GitHub, or the person knows exactly how to run it.
