#!/usr/bin/env -S python3 -I
"""Render the Dot Matrice backgrounds: one still dot grid per color.

Each frame is a dot every 11 px (the wallpaper's 7 px grid at 1.6x), centered
on pixel 5 of each cell, with the small soft profile the original stills used
(100% at the center, 85% one pixel out, 65% diagonally, 20% two pixels out),
drawn in the color over #0a0a0b. `--alpha` is the center's opacity.

  python3 -I tools/render_backgrounds.py [--alpha 0.32]

Needs ImageMagick (magick) to tile and write the PNGs.
"""
import argparse
import os
import subprocess
import tempfile

PALETTE = [
    ("white", "#f4f4f5"), ("ice-blue", "#6fd0ff"), ("sage", "#8fe57a"), ("amber", "#ffb52e"),
    ("soft-violet", "#b19bff"), ("purple", "#a45cff"), ("rose", "#ff7ab8"), ("teal", "#2fe6d2"),
    ("mint", "#6dffc9"), ("coral", "#ff7a5c"), ("steel", "#8fb4e8"), ("red", "#ff4d5a"),
    ("sand", "#e6c9a0"), ("dusk-blue", "#7f9bd6"), ("butter", "#f2e18c"), ("cobalt", "#5b7cff"),
    ("orchid", "#e07be0"), ("ash", "#a8a8b0"),
]
BACKGROUND = (0x0a, 0x0a, 0x0b)


def rgb(hexcolor):
    return tuple(int(hexcolor[i:i + 2], 16) for i in (1, 3, 5))


PERIOD = 11
CENTER = 5
# Opacity of a dot pixel by its distance from the center, as (|dx|, |dy|).
PROFILE = {(0, 0): 1.0, (0, 1): 0.85, (1, 0): 0.85, (1, 1): 0.65,
           (0, 2): 0.2, (2, 0): 0.2, (1, 2): 0.1, (2, 1): 0.1}


def tile(color, alpha):
    """One seamless 11x11 cell."""
    rows = []
    for y in range(PERIOD):
        row = bytearray()
        for x in range(PERIOD):
            a = alpha * PROFILE.get((abs(x - CENTER), abs(y - CENTER)), 0.0)
            row += bytes(round(c * a + b * (1 - a)) for c, b in zip(color, BACKGROUND))
        rows.append(bytes(row))
    return PERIOD, b"".join(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha", type=float, default=0.32)
    ap.add_argument("--size", default="1920x1200")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backgrounds"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for n, (name, hexcolor) in enumerate(PALETTE, 1):
            size, data = tile(rgb(hexcolor), a.alpha)
            ppm = os.path.join(tmp, f"{name}.ppm")
            with open(ppm, "wb") as f:
                f.write(b"P6 %d %d 255\n" % (size, size) + data)
            out = os.path.join(a.out, f"{n:02d}-{name}.png")
            subprocess.run(["magick", "-size", a.size, f"tile:{ppm}", "-strip", "-define", "png:compression-level=9", out], check=True)
            print(out)


if __name__ == "__main__":
    main()
