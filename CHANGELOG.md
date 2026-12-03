# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.0.0] - 2026-12-03

First public release.

### Added
- Profile README Studio agent skill: gather, interview, creative brief, build and ship workflow.
- Kit copied into each profile repository: palette generator with WCAG AA contrast,
  light/dark theme engine, card generators, daily card, live activity panel from the
  GitHub API, quality gate and a daily GitHub Actions refresh.
- Four built-in art directions (`soft`, `editorial`, `terminal`, `poster`) and
  references for the interview, art directions, reading a reference, SVG recipes,
  daily cards and GitHub setup.
- Four demo personas, a recipe gallery and a hand-drawn terminal hero example.
- Claude Code plugin marketplace entry.
- Documentation in English (default) and Portuguese, contributing guide,
  issue and pull request templates.
- CI that builds the kit from a clean copy on Python 3.10 and 3.13, on
  `actions/checkout@v7` and `actions/setup-python@v7` (Node.js 24).
- Author notice in each kit script, a credit comment in every generated SVG and
  `license` / `metadata` fields in `SKILL.md`.

[Unreleased]: https://github.com/emillybudri/profile-readme-studio/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/emillybudri/profile-readme-studio/releases/tag/v1.0.0
