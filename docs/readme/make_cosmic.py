#!/usr/bin/env python3
"""Generate docs/readme/cosmic-strip.svg — an edge-to-edge, narrow cosmic pixel banner.

A white pixel cat (traced from the reference pixel art) tumbles through a black
starfield with twinkling stars, a crescent moon, ringed planet, spiral galaxy,
shooting star and a tiny flying saucer. All animation is SMIL so it works when
embedded from a GitHub README via <img>.

Run:  python3 docs/readme/make_cosmic.py
"""
from __future__ import annotations

import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H = 1600, 240

# Pixel cat traced from the reference image (6.12px source grid -> 55x39 cells)
CAT_ROWS = [
    "0111000000000000000000000000000000000000000000000000000",
    "1000100000000000000000000000000000000000000000000000000",
    "1000010000000000000000000000000000000001100000000000000",
    "1000010000000000000000000000000000000010010000000000000",
    "0100001000000000000000000000000000000100001000000000000",
    "0100001000000000000000000000000000001100001000000000000",
    "0100000100000000000000000000000000010000001000000000000",
    "0100000100000000000000000010100000010000001100000000000",
    "0010000010001101000000001101010001100000001110000000000",
    "0010000010010010000000010010101110000000001100000000000",
    "0001000001100001000001101101010000000000010000001111110",
    "0001000001100001000010010010000000000000001011110000001",
    "0001000001100001000100001001000000000000000100000000001",
    "0001000001100001000100001010000000000000000000000000001",
    "0000100001100001000100000110000000000000000000000000011",
    "0000100001100000100100000110000000000000000000000000010",
    "0000100000100000100010000110000000000000000000000000110",
    "0000100000111100010010000010000000000000000000000001000",
    "0000100000100010011010000010000000000000000000000010000",
    "0000100000100001000110000000000000000000000000000100000",
    "0000010000100001000011000011100000000000000000001000000",
    "0000010000100001000001000100010000000000000000011000000",
    "0000010000100000100000000100001000000000000000010000000",
    "0000010000010000100000000100001000000000000001111000000",
    "0000010000010000100000000100000100000000000000111100000",
    "0000010000010000100000000010000100000000000011011000000",
    "0000001000010000011000000010000010000000001101101000000",
    "0000001000001000000100000001000001000000110010110000000",
    "0000001000001000000010000001000001000111000010110000000",
    "0000001000000000000010000000000000111100000001100000000",
    "0000000100000000000000000000000000100000000000000000000",
    "0000000010000000000000000000000001000000000000000000000",
    "0000000010000000000000000000000011000000000000000000000",
    "0000000001000000000000000000000110000000000000000000000",
    "0000000000100000000000000000001000000000000000000000000",
    "0000000000010000000000000000010000000000000000000000000",
    "0000000000001100000000000001100000000000000000000000000",
    "0000000000000011000000001110000000000000000000000000000",
    "0000000000000000111111111000000000000000000000000000000",
]


def merged_rects(cells: dict[tuple[int, int], str], cell: int, unit: int = 1) -> str:
    """Turn {(gx, gy): color} into merged horizontal <rect> runs."""
    by_color: dict[str, dict[int, list[int]]] = {}
    for (gx, gy), color in cells.items():
        by_color.setdefault(color, {}).setdefault(gy, []).append(gx)
    out: list[str] = []
    for color, rows in by_color.items():
        for gy, xs in sorted(rows.items()):
            xs = sorted(set(xs))
            start = prev = xs[0]
            for x in xs[1:] + [None]:
                if x is not None and x == prev + 1:
                    prev = x
                    continue
                out.append(
                    f'<rect x="{start * unit}" y="{gy * unit}" '
                    f'width="{(prev - start + 1) * unit}" height="{unit}" fill="{color}"/>'
                )
                if x is not None:
                    start = prev = x
    return "".join(out)


def cat_path(cell: int = 3) -> str:
    parts: list[str] = []
    for r, row in enumerate(CAT_ROWS):
        c = 0
        while c < len(row):
            if row[c] == "1":
                start = c
                while c < len(row) and row[c] == "1":
                    c += 1
                x, y, w = start * cell, r * cell, (c - start) * cell
                parts.append(f"M{x} {y}h{w}v{cell}h-{w}z")
            else:
                c += 1
    return "".join(parts)


def make_stars() -> str:
    rng = random.Random(20261220)
    out: list[str] = []

    # keep the hand-placed cosmic objects clean
    keep_out = [(112, 58, 46), (226, 158, 74), (1110, 62, 62), (1492, 160, 62)]
    keep_out_boxes = [(640, -10, 1050, 90)]

    def allowed(x: int, y: int) -> bool:
        if not (2 <= x <= W - 5 and 2 <= y <= H - 5):
            return False
        for cx, cy, r in keep_out:
            if (x - cx) ** 2 + (y - cy) ** 2 < r * r:
                return False
        for x0, y0, x1, y1 in keep_out_boxes:
            if x0 <= x <= x1 and y0 <= y <= y1:
                return False
        return True

    # tiny pixel dust + stars
    placed = 0
    while placed < 74:
        x, y = rng.randint(3, W - 6), rng.randint(3, H - 6)
        if not allowed(x, y):
            continue
        size = rng.choice([2, 2, 2, 3, 3])
        lo = round(rng.uniform(0.12, 0.3), 2)
        hi = round(rng.uniform(0.75, 1.0), 2)
        dur = round(rng.uniform(2.4, 6.2), 2)
        begin = -round(rng.uniform(0, 6), 2)
        out.append(
            f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#ffffff" opacity="{lo}">'
            f'<animate attributeName="opacity" values="{lo};{hi};{lo}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/></rect>'
        )
        placed += 1

    # 4-point pixel sparkles
    for _ in range(26):
        while True:
            x, y = rng.randint(8, W - 12), rng.randint(8, H - 12)
            if allowed(x, y):
                break
        scale = rng.choice([1.0, 1.0, 1.25, 1.5])
        hi = round(rng.uniform(0.82, 1.0), 2)
        dur = round(rng.uniform(2.2, 5.2), 2)
        begin = -round(rng.uniform(0, 5), 2)
        out.append(
            f'<g transform="translate({x} {y}) scale({scale})">'
            f'<g opacity="0.6">'
            f'<path d="M-1 -4h2v3h3v2h-3v3h-2v-3h-3v-2h3z" fill="#ffffff"/>'
            f'<animateTransform attributeName="transform" type="scale" '
            f'values="0.72;1.12;0.72" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.35;{hi};0.35" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/>'
            f"</g></g>"
        )
    return "".join(out)


def make_moon() -> str:
    cells: dict[tuple[int, int], str] = {}
    for gy in range(-13, 14):
        for gx in range(-13, 14):
            d1 = gx * gx + gy * gy
            if d1 <= 10.4 ** 2:
                # subtract an offset disc to leave a crescent
                d2 = (gx - 3.6) ** 2 + (gy + 1.2) ** 2
                if d2 > 8.6 ** 2:
                    color = "#ffe7ad"
                    if gx > 3 or gy > 4:
                        color = "#f5c977"
                    elif gx + gy < -3:
                        color = "#fff8dc"
                    cells[(gx, gy)] = color
    body = merged_rects(cells, cell=3, unit=3)
    # little star tucked inside the crescent's open side
    star = '<path d="M21 -1h2v2h2v2h-2v2h-2v-2h-2v-2h2z" fill="#fff8dc"/>'
    return f'''<g transform="translate(112 58)">
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -6; 0 0" dur="6.5s" repeatCount="indefinite"/>
    <g>
      <animateTransform attributeName="transform" type="rotate" values="-6; 6; -6" dur="8s" repeatCount="indefinite"/>
      {body}{star}
    </g>
  </g>
</g>'''


def make_planet() -> str:
    cell = 3
    back_ring: dict[tuple[int, int], str] = {}
    front_ring: dict[tuple[int, int], str] = {}
    planet: dict[tuple[int, int], str] = {}

    for gy in range(-8, 9):
        for gx in range(-20, 21):
            e = (gx / 17.0) ** 2 + (gy / 4.9) ** 2
            if 0.7 <= e <= 1.06:
                if gy < 0:
                    back_ring[(gx, gy)] = "#7e70d8"
                else:
                    front_ring[(gx, gy)] = "#e7ddff" if abs(gx) < 14 else "#b8a7ff"

    for gy in range(-12, 13):
        for gx in range(-12, 13):
            d = gx * gx + gy * gy
            if d <= 8.9 ** 2:
                color = "#b6a4ff"
                if 2 <= gy <= 3:
                    color = "#9684ee"
                if d <= 7.0 ** 2 and gx + gy < -3:
                    color = "#f3eeff"
                if gx > 4 and gy > 3:
                    color = "#8d7ae6"
                if d <= 1.6 ** 2:
                    color = "#e9e2ff"
                planet[(gx, gy)] = color

    # a tiny orbiting moon-sparkle
    spark = (
        '<g transform="translate(-58 -32)">'
        '<g><path d="M-1 -3h2v2h2v2h-2v2h-2v-2h-2v-2h2z" fill="#ffffff"/>'
        '<animate attributeName="opacity" values="0.25;1;0.25" dur="2.8s" repeatCount="indefinite"/>'
        "</g></g>"
    )
    return f'''<g transform="translate(226 158)">
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 5; 0 0" dur="7s" repeatCount="indefinite"/>
    {merged_rects(back_ring, cell, 3)}
    {merged_rects(planet, cell, 3)}
    {merged_rects(front_ring, cell, 3)}
    {spark}
  </g>
</g>'''


def make_galaxy() -> str:
    cell = 4
    cells: dict[tuple[int, int], str] = {}
    palette = ["#ffffff", "#d8ccff", "#c1b1ff", "#9fe4ff", "#8f86c9"]
    for arm in (0.0, math.pi):
        for s in range(0, 30):
            t = s * 0.42
            r = 0.9 + s * 0.36
            angle = arm + t
            gx = int(round(math.cos(angle) * r))
            gy = int(round(math.sin(angle) * r * 0.62))
            if s < 6:
                color = palette[0]
            elif s < 13:
                color = palette[1]
            elif s < 20:
                color = palette[2]
            elif s < 25:
                color = palette[3]
            else:
                color = palette[4]
            cells[(gx, gy)] = color
            # soften arms with a few neighbouring pixels
            if s > 4 and s % 2 == 0:
                cells[(gx, gy + 1)] = palette[min(4, max(0, (s // 7) + 1))]
            if 7 < s < 22 and s % 3 == 0:
                cells[(gx + 1, gy)] = palette[min(4, (s // 6) + 1)]
    # bright core
    for gx, gy in [(-1, 0), (0, 0), (1, 0), (0, -1), (0, 1)]:
        cells[(gx, gy)] = "#ffffff"
    # a couple of loose outer pixels
    for gx, gy in [(-13, -3), (13, 4), (-9, 7), (10, -7), (5, 9), (-5, -8)]:
        cells[(gx, gy)] = "#8f86c9"
    body = merged_rects(cells, cell, cell)
    return f'''<g transform="translate(1110 62)">
  <g opacity="0.92">
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="55s" repeatCount="indefinite"/>
    {body}
    <animate attributeName="opacity" values="0.7;1;0.7" dur="5.5s" repeatCount="indefinite"/>
  </g>
</g>'''


def make_ufo() -> str:
    cell = 4
    dome = {
        (gx, gy): ("#dff6ff" if gx < 0 else "#9fe4ff")
        for gy in range(-5, 0)
        for gx in range(-3, 4)
        if (gx / 3.3) ** 2 + ((gy + 0.5) / 4.4) ** 2 <= 1
    }
    dome[(0, -4)] = "#ffffff"
    hull = {}
    for gx in range(-9, 10):
        hull[(gx, 0)] = "#f4f0ff" if abs(gx) < 8 else "#b8a7ff"
    for gx in range(-6, 7):
        hull[(gx, 1)] = "#b8a7ff"
    for gx in range(-3, 4):
        hull[(gx, 2)] = "#8d7ae6"
    lights = [
        ((-6, 1), "#ff9ec4", "0s"),
        ((0, 1), "#ffe39a", "0.35s"),
        ((6, 1), "#ff9ec4", "0.7s"),
    ]
    light_svg = "".join(
        f'<rect x="{gx*cell}" y="{gy*cell}" width="{cell}" height="{cell}" fill="{color}">'
        f'<animate attributeName="opacity" values="1;0.25;1" dur="1.4s" begin="{begin}" repeatCount="indefinite"/>'
        f"</rect>"
        for (gx, gy), color, begin in lights
    )
    beam = "".join(
        f'<rect x="{gx*cell}" y="{gy*cell}" width="{cell}" height="{cell}" fill="#9fe4ff" opacity="0.25">'
        f'<animate attributeName="opacity" values="0.08;0.4;0.08" dur="2.6s" begin="{b}s" repeatCount="indefinite"/>'
        f"</rect>"
        for gx, gy, b in [(0, 3, 0), (-1, 5, .4), (1, 5, .8), (0, 7, .2), (-2, 8, .6), (2, 8, 1.0)]
    )
    return f'''<g transform="translate(1492 160)">
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 12 -4; 0 0; -10 -3; 0 0" dur="6.2s" repeatCount="indefinite"/>
    <g>
      <animateTransform attributeName="transform" type="rotate" values="-4; 4; -4" dur="7.5s" repeatCount="indefinite"/>
      {merged_rects(dome, cell, cell)}
      {merged_rects(hull, cell, cell)}
      {light_svg}
      {beam}
    </g>
  </g>
</g>'''


def make_comet() -> str:
    # pixel comet drawn in local coordinates; moves diagonally down-right
    spark = (
        '<rect x="0" y="0" width="6" height="6" fill="#ffffff"/>'
        '<rect x="6" y="2" width="3" height="2" fill="#ffffff"/>'
        '<rect x="2" y="-4" width="2" height="3" fill="#ffffff"/>'
        '<rect x="-10" y="-2" width="8" height="3" fill="#fff4d6" opacity="0.8"/>'
        '<rect x="-20" y="-4" width="8" height="2" fill="#d8ccff" opacity="0.6"/>'
        '<rect x="-30" y="-6" width="8" height="2" fill="#9fe4ff" opacity="0.38"/>'
        '<rect x="-36" y="-11" width="4" height="2" fill="#ffffff" opacity="0.28"/>'
    )
    def group(dur: str, begin: str, x0: int, y0: int, x1: int, y1: int) -> str:
        return f'''<g>
  <animateTransform attributeName="transform" type="translate" values="{x0} {y0}; {x1} {y1}" dur="{dur}" begin="{begin}" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.1 0.3 1"/>
  <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.12;0.78;1" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>
  {spark}
</g>'''
    # second, smaller one further right for depth
    small_spark = (
        '<rect x="0" y="0" width="4" height="4" fill="#e7ddff"/>'
        '<rect x="-7" y="-2" width="6" height="2" fill="#c1b1ff" opacity="0.6"/>'
        '<rect x="-14" y="-4" width="6" height="2" fill="#9fe4ff" opacity="0.35"/>'
    )
    return (
        group("6.5s", "1.2s", 640, 8, 1035, 82)
        + group("9s", "5.2s", 1370, 34, 1130, 86)
    )


def make_cat() -> str:
    cell = 3
    width = len(CAT_ROWS[0]) * cell
    height = len(CAT_ROWS) * cell
    cx, cy = width / 2, height / 2
    path = cat_path(cell)
    trail = (
        f'<g transform="translate(0 0)">'
        f'<g transform="translate(-18 20)"><g opacity="0.8"><path d="M-1 -4h2v3h3v2h-3v3h-2v-3h-3v-2h3z" fill="#ffffff"/>'
        f'<animate attributeName="opacity" values="0.2;1;0.2" dur="2.4s" repeatCount="indefinite"/></g></g>'
        f'<g transform="translate({width + 16} 8)"><g opacity="0.8"><path d="M-1 -4h2v3h3v2h-3v3h-2v-3h-3v-2h3z" fill="#fff4d6"/>'
        f'<animate attributeName="opacity" values="1;0.2;1" dur="3.1s" repeatCount="indefinite"/></g></g>'
        f'<g transform="translate({width + 26} {height - 24})"><g opacity="0.7"><path d="M-1 -4h2v3h3v2h-3v3h-2v-3h-3v-2h3z" fill="#c1b1ff"/>'
        f'<animate attributeName="opacity" values="0.3;0.95;0.3" dur="2.8s" repeatCount="indefinite"/></g></g>'
        f'<g transform="translate(-10 {height + 10})"><g opacity="0.7"><path d="M-1 -4h2v3h3v2h-3v3h-2v-3h-3v-2h3z" fill="#ffffff"/>'
        f'<animate attributeName="opacity" values="0.25;1;0.25" dur="3.4s" repeatCount="indefinite"/></g></g>'
        f"</g>"
    )
    return f'''<g opacity="0">
  <animateTransform attributeName="transform" type="translate" values="1410 -140; 430 262" dur="15s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.38 0.02 0.62 0.98"/>
  <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.07;0.88;1" dur="15s" repeatCount="indefinite"/>
  {trail}
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 18 0; 0 0; -18 0; 0 0" dur="6.5s" repeatCount="indefinite"/>
    <g>
      <animateTransform attributeName="transform" type="rotate" values="-26 {cx} {cy}; 18 {cx} {cy}; -12 {cx} {cy}; 24 {cx} {cy}; -26 {cx} {cy}" dur="7.5s" repeatCount="indefinite"/>
      <path d="{path}" fill="#ffffff"/>
    </g>
  </g>
</g>'''


def build() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Pixel-art cosmic strip: a white pixel cat tumbles through a starry sky past a crescent moon, ringed planet, spiral galaxy, shooting stars and a small flying saucer">
  <rect width="{W}" height="{H}" fill="#04040b"/>
  <g aria-hidden="true">
    {make_stars()}
    {make_moon()}
    {make_planet()}
    {make_galaxy()}
    {make_comet()}
    {make_ufo()}
    {make_cat()}
  </g>
</svg>
'''


def main() -> None:
    out = HERE / "cosmic-strip.svg"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
