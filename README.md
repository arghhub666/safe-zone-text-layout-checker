# Safe-Zone Text Layout Checker

[![CI](https://github.com/arghhub666/safe-zone-text-layout-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/arghhub666/safe-zone-text-layout-checker/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Agensi](https://img.shields.io/badge/Agensi-free_skill-7c3aed)](https://agensi.io/skills/safe-zone-text-layout-checker)

A free AI-agent skill that checks on-screen text in vertical 9:16
videos (1080 x 1920) against the areas Instagram Reels, TikTok, and
YouTube Shorts cover with buttons, captions, and progress bars.

Get it on Agensi: https://agensi.io/skills/safe-zone-text-layout-checker

## What it checks

- Safe zones per platform, plus one shared band for posting the
  same file everywhere: text between x=60 and x=900, below y=260,
  above y=1400
- Where hooks, main cards, subtitles, and calls to action belong
- Minimum font sizes and a word limit per card
- Estimated text width, so long lines get shortened before they clip
- Contrast against the background behind each card

A small Python script is included in the skill package. Feed it a
JSON list of text cards and it reports pass or fail per card, with
the exact clash and the smallest fix.

## Example result

From the test run: a hook at y=340 in 72px passed at 12.5:1
contrast. A subtitle ending at y=1618 was flagged inside TikTok's
caption block. A call to action under the right rail at 40px and
1.3:1 contrast was flagged three ways. The fixed versions passed.

## Honest limits

The margins are working values, not a platform guarantee. Apps move
buttons without asking, so confirm one published video on a real
phone before locking a series format around these numbers. The
skill checks layouts; it does not edit or upload video.

## What's inside

This repository contains the complete free skill package:

- `SKILL.md`
- `scripts/check_layout.py`
- `references/platform-zones.md`
- `LICENSE` - MIT License
- `.github/workflows/ci.yml` - automated checks that run on every push

The same skill is also listed for free on Agensi: https://agensi.io/skills/safe-zone-text-layout-checker

## License

[MIT](LICENSE). Copyright (c) 2026 ARGH.
