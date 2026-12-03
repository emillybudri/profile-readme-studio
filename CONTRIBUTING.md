# Contributing

Thank you for helping more developers have a profile that feels like them.

## Good first contributions

- **A daily-card niche**: add a row to `references/daily-cards.md` with three ideas
  that pass the checklist there (on-niche, useful in 10 seconds, evergreen, 30+ items, drawable).
- **A curated palette**: add it to `references/interview.md` and paste the contrast
  report from `scripts/palette.py`. All roles must reach AA.
- **An icon**: draw it on a 48×48 grid with 2.6px round strokes, add it to `ICONS`
  in `kit/scripts/svgkit.py` and regenerate the gallery.
- **A hand-drawn example** in `examples/`: tokens only, reduced-motion safe, with a
  comment block explaining the technique.
- **Translations** of the activity panel labels for `references/github-setup.md`.

## Ground rules

1. **Standard library only** in `kit/scripts/`. People run these in a two-minute
   GitHub Action; nothing to install.
2. **No raw hex in masters.** Colors are `{{c:role}}` tokens so dark mode works.
3. **Motion is optional for the viewer.** Every animation stops under
   `prefers-reduced-motion`, and animated classes never sit on elements with a
   `transform` attribute (see the cookbook, section 4).
4. **Accuracy over volume** in any content (daily items, sources, quotes).
5. **Keep the skill agent-agnostic.** Instructions should work for any agent that
   can read files and run Python.

## Before opening a pull request

```bash
rm -rf /tmp/profile && cp -r skills/profile-readme-studio/kit /tmp/profile
cd /tmp/profile
python scripts/palette.py "#4f46e5" --write
python scripts/build.py --demo --readme --preview   # open preview.html, check both themes
python scripts/check.py                             # must report 0 errors
```

If you changed a visual, attach light and dark screenshots. Taking them headless:

```bash
chrome --headless=new --force-prefers-reduced-motion --window-size=1600,2400 \
  --screenshot=preview.png file:///tmp/profile/preview.html
```

If you changed the demo or the gallery, regenerate them: copy the built SVGs from
`/tmp/profile/assets/` into `docs/demo/`, and run `python skills/profile-readme-studio/examples/make_gallery.py`.

## Code of conduct

Be kind, assume good intent, and keep feedback about the work. Harassment of any
kind is not tolerated. Report problems to the maintainer through a private
GitHub message or a security advisory.
