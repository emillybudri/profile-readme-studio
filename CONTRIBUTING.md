# Contributing

Thank you for helping more developers have a profile that feels like them.
Issues and pull requests are welcome in English or Portuguese.

## Repository layout

```
.claude-plugin/marketplace.json   Claude Code plugin marketplace entry
skills/profile-readme-studio/     the skill itself (what users install)
├─ SKILL.md                       the workflow the agent follows
├─ references/                    interview, art directions, SVG cookbook, daily cards, GitHub setup
├─ examples/                      hand-drawn masters and the recipe gallery (make_gallery.py)
└─ kit/                           copied into each person's profile repository
docs/                             README demos: personas/*.json → demo/<persona>/ (build_demos.py)
.github/workflows/ci.yml          builds the kit from a clean copy and runs the quality gate
```

## Good first contributions

All paths below are relative to `skills/profile-readme-studio/`.

- **A daily-card niche**: add a row to `references/daily-cards.md` with three ideas
  that pass the checklist there (on-niche, useful in 10 seconds, evergreen, 30+ items, drawable).
- **A curated palette**: add it to the *Curated palettes* list in `references/interview.md`
  and paste the contrast report from `kit/scripts/palette.py`. All roles must reach AA.
- **An art direction**: describe it in `references/art-directions.md` (shapes, type, texture,
  motion, which niches it fits).
- **An icon**: draw it on a 48×48 grid with 2.6px round strokes, add it to `ICONS`
  in `kit/scripts/svgkit.py` and regenerate the gallery.
- **A hand-drawn example** in `examples/`: tokens only, reduced-motion safe, with a
  comment block explaining the technique.
- **Translations** of the activity panel labels: add a ready-to-paste `telemetry.labels`
  block for your language to `references/github-setup.md`.

## Ground rules

1. **Standard library only** in `kit/scripts/`. People run these in a two-minute
   GitHub Action; nothing to install.
2. **No raw hex in masters.** Colors are `{{c:role}}` tokens so dark mode works.
3. **Motion is optional for the viewer.** Every animation stops under
   `prefers-reduced-motion`, and animated classes never sit on elements with a
   `transform` attribute (see section 4 of `references/svg-cookbook.md`).
4. **Accuracy over volume** in any content (daily items, sources, quotes).
5. **Keep the skill agent-agnostic.** Instructions should work for any agent that
   can read files and run Python.
6. **Keep the notices.** The header line of each kit script and the credit comment
   in generated SVGs stay, as the [MIT License](./LICENSE) requires.

## Before opening a pull request

Run the same checks as CI (Python 3.10+):

```bash
rm -rf /tmp/profile && cp -r skills/profile-readme-studio/kit /tmp/profile
cd /tmp/profile
python scripts/palette.py "#4f46e5" --secondary "#e11d48" --tertiary "#0891b2" --write
python scripts/build.py --demo --readme --preview   # open preview.html, check both themes
python scripts/check.py                             # must report 0 errors
```

If you changed a visual, attach light and dark screenshots. Taking them headless:

```bash
chrome --headless=new --force-prefers-reduced-motion --window-size=1600,2400 \
  --screenshot=preview.png file:///tmp/profile/preview.html
```

If you changed a generator or an example, regenerate what the READMEs show:

```bash
python docs/build_demos.py                                   # docs/demo/<persona>/
python skills/profile-readme-studio/examples/make_gallery.py # examples/rendered/
```

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org), in English:

```
feat: add a timeline card generator
fix: keep long names inside the hero card
docs: explain the PROFILE_TOKEN scopes
ci: test on Python 3.13
chore: regenerate the demo profiles
```

Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `ci`, `chore`.
Add a line to [CHANGELOG.md](./CHANGELOG.md) under *Unreleased* for anything users notice.

## Code of conduct

Be kind, assume good intent, and keep feedback about the work. Harassment of any
kind is not tolerated. Report problems to the maintainer through a private
GitHub message or a [security advisory](https://github.com/emillybudri/profile-readme-studio/security/advisories/new).
