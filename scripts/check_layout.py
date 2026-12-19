#!/usr/bin/env python3
"""Check vertical-video text cards against platform safe zones.

Canvas: 1080 x 1920. Input is a JSON file holding a list of cards:

    [
      {"text": "Three hearts,", "role": "hook", "x": 80, "y": 340,
       "font_size": 72, "color": "#FFFFFF", "background": "#12355B"}
    ]

Roles: hook, main, subtitle, cta, label. Colours are hex strings.
Optional "platform": "reels", "tiktok", "shorts", or "shared"
(the default, strictest band for posting everywhere).

The margins are working values. Platforms move their buttons, so a
pass means clear by a sensible margin, not a guarantee. Confirm one
published video on a real phone.

Exit code 0 when every card passes, 1 when any violation is found.
"""

import json
import sys

CANVAS_W = 1080
CANVAS_H = 1920

# top: text must start at or below this y
# bottom: text must end at or above this y
# right: text must end at or left of this x
BANDS = {
    "shared": {"left": 60, "right": 900, "top": 260, "bottom": 1400},
    "reels": {"left": 60, "right": 900, "top": 250, "bottom": 1440},
    "tiktok": {"left": 60, "right": 900, "top": 240, "bottom": 1400},
    "shorts": {"left": 60, "right": 910, "top": 240, "bottom": 1500},
}

MIN_FONT = {"hook": 64, "main": 54, "subtitle": 44, "cta": 44, "label": 36}
MAX_WORDS = 7
MAX_LINES = 2
CHAR_WIDTH_FACTOR = 0.52  # bold sans-serif average, spaces included
LINE_HEIGHT_FACTOR = 1.2
MIN_CONTRAST = 4.5


def luminance(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def channel(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(color_a, color_b):
    la, lb = luminance(color_a), luminance(color_b)
    lighter, darker = max(la, lb), min(la, lb)
    return (lighter + 0.05) / (darker + 0.05)


def check_card(card):
    problems = []
    text = card.get("text", "")
    role = card.get("role", "main")
    x = card.get("x", 60)
    y = card.get("y", 300)
    size = card.get("font_size", 54)
    platform = card.get("platform", "shared")
    band = BANDS.get(platform, BANDS["shared"])

    lines = text.split("\n")
    width = max((len(line) for line in lines), default=0) * CHAR_WIDTH_FACTOR * size
    height = len(lines) * LINE_HEIGHT_FACTOR * size
    words = len(text.split())

    if x < band["left"]:
        problems.append(f"starts at x={x}, left margin is {band['left']}")
    if x + width > band["right"]:
        problems.append(
            f"ends near x={round(x + width)}, right rail starts at {band['right']}"
        )
    if y < band["top"]:
        problems.append(f"starts at y={y}, top bar covers down to {band['top']}")
    if y + height > band["bottom"]:
        problems.append(
            f"ends near y={round(y + height)}, caption block starts at {band['bottom']}"
        )
    if size < MIN_FONT.get(role, 44):
        problems.append(f"font {size}px is below the {MIN_FONT.get(role, 44)}px minimum for {role}")
    if words > MAX_WORDS:
        problems.append(f"{words} words on one card, keep to {MAX_WORDS} or fewer")
    if len(lines) > MAX_LINES:
        problems.append(f"{len(lines)} lines, keep to {MAX_LINES} or fewer")

    color, background = card.get("color"), card.get("background")
    ratio = None
    if color and background:
        ratio = contrast_ratio(color, background)
        if ratio < MIN_CONTRAST:
            problems.append(
                f"contrast {ratio:.1f}:1 is below {MIN_CONTRAST}:1, "
                "add an outline or backing panel"
            )

    return {
        "text": text,
        "role": role,
        "platform": platform,
        "est_width": round(width),
        "est_height": round(height),
        "contrast": round(ratio, 1) if ratio else None,
        "problems": problems,
    }


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        cards = json.load(f)
    failed = 0
    for card in cards:
        result = check_card(card)
        status = "PASS" if not result["problems"] else "FAIL"
        if result["problems"]:
            failed += 1
        print(
            f"[{status}] {result['role']}: {result['text']!r} "
            f"(about {result['est_width']}x{result['est_height']}px"
            + (f", contrast {result['contrast']}:1" if result["contrast"] else "")
            + ")"
        )
        for problem in result["problems"]:
            print(f"       - {problem}")
    print(f"\n{len(cards) - failed} of {len(cards)} cards pass.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
