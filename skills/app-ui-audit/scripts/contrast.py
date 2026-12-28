#!/usr/bin/env python3
"""WCAG contrast between a text color and its background.

Usage: contrast.py TEXT BACKGROUND
Colors: #RGB, #RRGGBB or #RRGGBBAA (alpha last). Transparent text is blended
over the background first. For Flutter's 0xAARRGGBB, move the alpha to the end.
"""
import sys


def parse(value):
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if len(v) == 6:
        v += "FF"
    if len(v) != 8:
        raise ValueError(f"not a color: {value}")
    r, g, b, a = (int(v[i:i + 2], 16) for i in (0, 2, 4, 6))
    return (r, g, b), a / 255


def luminance(rgb):
    def channel(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = map(channel, rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(text, background):
    fg, alpha = parse(text)
    bg, bg_alpha = parse(background)
    if bg_alpha < 1:
        raise ValueError("background must be opaque")
    fg = tuple(f * alpha + b * (1 - alpha) for f, b in zip(fg, bg))
    hi, lo = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        ratio = contrast(sys.argv[1], sys.argv[2])
    except ValueError as error:
        sys.exit(f"error: {error}")
    # Truncate, so 4.499 is never shown as a passing 4.5.
    print(f"{int(ratio * 100) / 100:.2f}:1")
    print("normal text (4.5):", "pass" if ratio >= 4.5 else "FAIL")
    print("large text, icons (3.0):", "pass" if ratio >= 3 else "FAIL")
