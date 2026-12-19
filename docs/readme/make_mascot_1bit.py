#!/usr/bin/env python3
"""Generate 1-bit pixel-art versions of the official Rythamo Studio mascot (Pushpa-CLI).

Derived from the official outlined mascot vector in rythamo-brand-kit
(mascot/outline_light/mascot_outline_light_ready.svg), rasterised to a 96×96
pixel grid and rebuilt as crisp SVG rectangles on pure black.

Outputs (docs/readme/):
  rythamo-mascot-1bit.svg            static 512×512 1-bit mascot (white on black)
  rythamo-mascot-1bit-animated.svg   animated blink + float + twinkling pixel stars
"""
from __future__ import annotations

import io
from collections import deque
from pathlib import Path

import cairosvg
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
BRAND_KIT = Path("/home/rythamo/data/rythamo-brand-kit")
MASCOT_SVG = BRAND_KIT / "mascot/outline_light/mascot_outline_light_ready.svg"

GRID = 96
CELL = 4
CANVAS = 512
OFFSET = (CANVAS - GRID * CELL) // 2  # 64


def build_grid() -> tuple[np.ndarray, np.ndarray]:
    raw = MASCOT_SVG.read_text()
    png = cairosvg.svg2png(
        bytestring=raw.encode(), output_width=1024, output_height=1024,
        background_color="#000000",
    )
    im = Image.open(io.BytesIO(png)).convert("L")
    small = np.array(im.resize((GRID, GRID), Image.Resampling.BOX), dtype=np.float32) / 255.0
    mask = small > 0.42  # True = white mascot pixels

    # face = black holes fully enclosed inside the silhouette
    black = ~mask
    reachable = np.zeros_like(black)
    q: deque[tuple[int, int]] = deque()
    for y in range(GRID):
        for x in (0, GRID - 1):
            if black[y, x] and not reachable[y, x]:
                reachable[y, x] = True
                q.append((y, x))
    for x in range(GRID):
        for y in (0, GRID - 1):
            if black[y, x] and not reachable[y, x]:
                reachable[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < GRID and 0 <= xx < GRID and black[yy, xx] and not reachable[yy, xx]:
                reachable[yy, xx] = True
                q.append((yy, xx))

    face = black & ~reachable
    body = mask | face  # silhouette including the face area (face painted black on top)
    return body, face


def run_path(mask: np.ndarray) -> str:
    """Merge horizontal runs of True cells into one SVG path (cell units)."""
    parts: list[str] = []
    for r in range(GRID):
        c = 0
        while c < GRID:
            if mask[r, c]:
                start = c
                while c < GRID and mask[r, c]:
                    c += 1
                parts.append(f"M{start} {r}h{c - start}v1h-{c - start}z")
            else:
                c += 1
    return "".join(parts)


def sparkle(x: int, y: int, size: int) -> str:
    """Small 1-bit pixel star (plus-shape) centred at x,y."""
    if size == 1:
        return f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" fill="#ffffff"/>'
    s = CELL
    arm = size  # arm length in cells
    rects = [f'<rect x="{x - s//2}" y="{y - s//2}" width="{s}" height="{s}" fill="#ffffff"/>']
    for i in range(1, arm + 1):
        rects.append(f'<rect x="{x}" y="{y - s//2 - i*s}" width="{s}" height="{s}" fill="#ffffff"/>')
        rects.append(f'<rect x="{x}" y="{y - s//2 + (arm + i)*s}" width="{s}" height="{s}" fill="#ffffff"/>')
    return "".join(rects)


def star_shape(cx: int, cy: int, r: int = 4) -> str:
    """1-bit plus-shaped star made of 4px blocks, centred near cell grid."""
    s = CELL
    # diamond-ish plus: centre 2x2 + four arms
    rects = []
    for dy, dx in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)]:
        rects.append(f'<rect x="{cx + dx*s}" y="{cy + dy*s}" width="{s}" height="{s}" fill="#ffffff"/>')
    return "".join(rects)


def build(animated: bool = False) -> str:
    body, face = build_grid()
    body_d = run_path(body)
    face_d = run_path(face)

    stars = ""
    if animated:
        # 1-bit pixel stars / dust in the free black space around the mascot
        star_data = [
            (36, 30, 1), (448, 42, 2), (22, 196, 1), (466, 232, 2),
            (44, 446, 2), (452, 444, 1), (224, 14, 1), (212, 482, 1),
            (118, 46, 1), (396, 452, 1), (16, 330, 1), (478, 360, 1),
        ]
        parts = []
        for i, (x, y, arm) in enumerate(star_data):
            dur = round(2.2 + (i % 5) * 0.55, 2)
            begin = -round((i * 0.47) % 4, 2)
            if arm == 1:
                shape = f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" fill="#ffffff"/>'
            else:
                shape = star_shape(x, y)
            parts.append(
                f'<g opacity="0.25">{shape}'
                f'<animate attributeName="opacity" values="0.2;1;0.2" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
                f'</g>'
            )
        stars = "\n    ".join(parts)

    body_group = (
        f'<g transform="translate({OFFSET},{OFFSET}) scale({CELL})" shape-rendering="crispEdges">'
        f'<path d="{body_d}" fill="#ffffff"/></g>'
    )
    face_group = (
        f'<g transform="translate({OFFSET},{OFFSET}) scale({CELL})" shape-rendering="crispEdges">'
        f'<path d="{face_d}" fill="#000000"/></g>'
    )

    if animated:
        content = f'''  <rect width="{CANVAS}" height="{CANVAS}" fill="#000000"/>
  {stars}
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -6; 0 0" dur="3.6s" repeatCount="indefinite"/>
    {body_group}
    <g>
      <animate attributeName="opacity" values="1;1;0;1;1" keyTimes="0;0.8;0.86;0.9;1" dur="4.8s" repeatCount="indefinite"/>
      {face_group}
    </g>
  </g>'''
    else:
        content = f'''  <rect width="{CANVAS}" height="{CANVAS}" fill="#000000"/>
  {body_group}
  {face_group}'''

    title = "Animated 1-bit pixel-art Pushpa-CLI mascot — white flower-brace silhouette with a blinking >_ face on black" if animated else "1-bit pixel-art Pushpa-CLI mascot — white flower-brace silhouette with a >_ face on pure black"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" width="{CANVAS}" height="{CANVAS}" role="img" aria-label="{title}">
{content}
</svg>
'''


def main() -> None:
    static = HERE / "rythamo-mascot-1bit.svg"
    anim = HERE / "rythamo-mascot-1bit-animated.svg"
    static.write_text(build(False), encoding="utf-8")
    anim.write_text(build(True), encoding="utf-8")
    print(static.name, static.stat().st_size, "bytes")
    print(anim.name, anim.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
