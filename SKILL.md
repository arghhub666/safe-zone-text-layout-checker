---
name: safe-zone-text-layout-checker
description: Check on-screen text in vertical 9:16 videos (1080 x 1920) against the areas Reels, TikTok, and Shorts cover with buttons, captions, and progress bars. Use when a creator wants to know whether titles, hooks, subtitles, or calls to action will stay readable, or wants a layout fixed before uploading.
---

# Safe-Zone Text Layout Checker

Most vertical videos do not fail because the text is ugly. They fail
because the last word sits under the comment button, or the subtitle
runs into the caption the platform prints over the bottom of the frame.

This skill checks a text layout before upload, on a 1080 x 1920
canvas, and says plainly which cards pass, which ones clash with the
platform interface, and what to move or shorten.

One warning first: the margins here are working values, measured from
how the three apps draw their interface today. Platforms move buttons
without asking. Treat a pass as "clear by a sensible margin", then
confirm one published episode on a real phone before you lock a
series format around these numbers.

## The shared safe band

If a video goes to more than one platform, lay text out for the
strictest case. On a 1080 x 1920 canvas, keep essential text inside:

- **Left:** x = 60 or further right
- **Right:** text ends at or before x = 900
- **Top:** y = 260 or lower
- **Bottom:** text ends at or before y = 1400

That leaves the right rail (like, comment, share buttons), the top
bar (search, camera, live badges), and the bottom block (username,
caption, music line, progress bar) free to do their worst.

## Working margins per platform

These are the areas each app tends to cover. They are deliberately a
little generous. A card that only just clears a line here will often
still read fine in the app, but it has no room left when the app
changes.

| Platform | Keep text below | Keep text above | Right rail starts | Notes |
| --- | --- | --- | --- | --- |
| Instagram Reels | y = 250 | y = 1440 | x = 900 | Caption and audio line sit low; the progress bar is at the very bottom |
| TikTok | y = 240 | y = 1400 | x = 900 | Description and music line take more room than Reels; ads add a button low on the right |
| YouTube Shorts | y = 240 | y = 1500 | x = 910 | Title and channel row sit low; the progress bar is thin but always there |

Posting the same file everywhere? Use the shared band above. It costs
a little space and saves re-editing per platform.

## Where each kind of text belongs

- **Hook or title:** y = 300 to 560. High enough to read first, low
  enough to clear the top bar. One or two lines.
- **Main point cards:** y = 600 to 1150. The middle of the frame is
  the safest ground on all three apps.
- **Subtitles:** y = 1150 to 1400. Below the subject's face, above
  the caption block. If subtitles must sit lower, shorten the
  platform caption so the two do not stack.
- **Call to action:** y = 1250 to 1400, left of x = 900. Never put
  the one line you want acted on in the bottom 400 pixels, where the
  caption and buttons live.
- **Small labels** (episode number, source, watermark): inside the
  band like everything else. A label at the very bottom is a label
  nobody reads.

## Size, length, and width

Phone screens are small and often watched in daylight. Working
minimums at 1080 x 1920:

- Hook or title: 64 to 84 px
- Main cards: 54 to 72 px
- Subtitles: 44 to 56 px
- Small labels: 36 px or larger. Below 32 px, assume it is decoration,
  not information.

Length rules that keep cards readable at a glance:

- **3 to 7 words per card.** More than that belongs in the voiceover
  or the caption, not on screen.
- **At most 2 lines.** A third line means the card is a paragraph.
- **Text width at most 840 px** (x = 60 to 900). Estimate width
  before rendering: bold sans-serif averages about 0.52 x font size
  per character, spaces included. At 64 px that is roughly 25
  characters per line. At 54 px, roughly 30.
- If a line is too wide, shorten the words first. Shrinking the font
  to fit a long line trades one problem for another.

## Contrast

Text over moving video needs help:

- Aim for a contrast ratio of at least 4.5 to 1 between text and
  the background behind it. 7 to 1 is comfortable.
- White text on a bright sky, pale wall, or light clothing fails
  even at large sizes. Add a dark outline, a soft shadow, or a
  semi-transparent backing panel, then check again.
- Check the brightest frame the card appears over, not the average
  frame. One white flash behind white text is enough to lose the
  line.

## How to run a check

1. List every text card: the words, its role (hook, main, subtitle,
   call to action, label), its top-left position, font size, text
   colour, and the background colour behind it.
2. Check each card against the band for the target platform, or the
   shared band for multi-platform posting.
3. Check width, lines, word count, and font size against the rules
   above.
4. Check contrast against the brightest background the card crosses.
5. Report per card: pass, or the exact clash (right rail, caption
   block, too wide, too small, low contrast) and the smallest fix:
   move up, shorten, split into two cards, enlarge, or add backing.

The package includes `scripts/check_layout.py`, a standard-library
Python checker. Feed it a JSON list of cards and it reports every
violation with the numbers. Run it when a terminal is available;
otherwise apply the same rules by hand and show the arithmetic.

## Layouts that pass and fail

Pass: hook "Three hearts, one octopus" at x = 80, y = 340, 72 px,
white on dark blue. Width about 940 px is too wide, so it breaks
into two lines, "Three hearts," and "one octopus", each under
700 px. Inside the band, clear of every button.

Fail: subtitle at y = 1560 across the full width. On TikTok that is
inside the description block, and the last words run under the share
button. Fix: move it to y = 1280 and cap the width at 840 px.

Fail: call to action "Follow for part two" at x = 700, y = 1500,
40 px, white on a pale background. It sits in the caption block,
under the right rail, too small, and low contrast. Fix: x = 80,
y = 1300, 54 px, dark backing panel.

## Confirm on a real phone

Margins drift. Once per series, and after any app redesign:

1. Publish or privately upload one episode.
2. Watch it in the app, full screen, sound off. Read every card.
3. Screenshot the busiest frame and compare it with your layout.
4. If a button has moved into your band, shrink the band in your
   template and keep the new numbers with the series notes.

## What this does not do

It does not edit video, burn in subtitles, or upload anything. It
checks a layout you describe, or a list of cards you give the
script, and tells you what will clash. The render stays with your
editor of choice.
