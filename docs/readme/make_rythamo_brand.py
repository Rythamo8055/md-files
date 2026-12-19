#!/usr/bin/env python3
"""Generate animated Rythamo-brand README banners using the official brand kit vectors.

Outputs:
  docs/readme/rythamo-brand-indigo.svg   Indigo Main (dark / default)
  docs/readme/rythamo-brand-khadi.svg    Khadi Light M3 (light)

Uses the official brand kit at /home/rythamo/data/rythamo-brand-kit:
  - official outlined Rythamo Studio lockup (Archivo + Source Code Pro -> SVG paths)
  - official Pushpa-CLI mascot (Flower x { >_ }) with halo/rim rules
  - locked Solar Shock triad: #2329A8 / #F2E7E1 / #FF9B29
  - M3 Expressive shapes, code glyph field, wavy saffron track
All animations are SMIL so they run inside <img> on GitHub.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

BRAND_KIT = Path("/home/rythamo/data/rythamo-brand-kit")
sys.path.insert(0, str(BRAND_KIT))
import generate_banners_and_moodboard as BK  # noqa: E402

HERE = Path(__file__).resolve().parent

INDIGO = BK.INDIGO
INDIGO_DEEP = BK.INDIGO_DEEP
INDIGO_MID = BK.INDIGO_MID
INK_HALO = BK.INK_HALO
COTTON = BK.COTTON
COTTON_TONAL = "#E5D9D2"
SAFFRON = BK.SAFFRON
MUTED_INDIGO = BK.MUTED_INDIGO
WHITE = "#FFFFFF"

W, H = 1600.0, 400.0
KICKER = "[ GITHUB.COM/RYTHAMO8055 ]"
HEAD_LINES = ["Open M3 kits, kinetic web", "systems & shipped apps."]
SUB_LINE = "Reusable Material 3 Expressive components, Android/Flutter apps & fast Next.js tooling."


def chip_path(x: float, y: float, w: float, h: float, flipped: bool = False) -> str:
    r_lg, r_sm = min(20.0, h * 0.45), min(6.0, h * 0.16)
    r_tl, r_tr, r_br, r_bl = (r_lg, r_sm, r_lg, r_sm) if flipped else (r_sm, r_lg, r_sm, r_lg)
    return (
        f"M {x + r_tl:.2f},{y:.2f} H {x + w - r_tr:.2f} Q {x + w:.2f},{y:.2f} {x + w:.2f},{y + r_tr:.2f} "
        f"V {y + h - r_br:.2f} Q {x + w:.2f},{y + h:.2f} {x + w - r_br:.2f},{y + h:.2f} "
        f"H {x + r_bl:.2f} Q {x:.2f},{y + h:.2f} {x:.2f},{y + h - r_bl:.2f} "
        f"V {y + r_tl:.2f} Q {x:.2f},{y:.2f} {x + r_tl:.2f},{y:.2f} Z"
    )


def chip(
    x: float,
    y: float,
    label: str,
    *,
    bg: str,
    fg: str,
    border: str | None = None,
    border_opacity: float = 1.0,
    font_size: float = 15.0,
    h: float = 42.0,
    pad_x: float = 17.0,
    family: str = "archivo",
    weight: int = 800,
    flipped: bool = False,
) -> tuple[str, float]:
    tt = BK.get_tt(family, weight)
    tw = BK.measure_text(tt, label, font_size, tracking=0.3)
    w = tw + pad_x * 2
    d = chip_path(x, y, w, h, flipped)
    fill_attr = 'fill="none"' if bg == "none" else f'fill="{bg}"'
    stroke_attr = ""
    if border:
        stroke_attr = f' stroke="{border}" stroke-width="1.6" stroke-opacity="{border_opacity:.2f}"'
    t_svg, _ = BK.svg_text(
        x + w / 2.0, y + h / 2.0 + font_size * 0.35, label,
        family=family, weight=weight, size=font_size, fill=fg, tracking=0.3, anchor="center",
    )
    return f'<path d="{d}" {fill_attr}{stroke_attr}/>\n    {t_svg}', w


def animated_mascot(
    expr: str,
    cx: float,
    cy: float,
    size: float,
    *,
    body_col: str,
    rim_col: str,
    face_col: str,
    halo_col: str | None = None,
    rim_w: float = 8.0,
    halo_w: float = 14.0,
) -> str:
    """Official mascot with halo/rim rules + SMIL blink on the >_ face."""
    raw = (BK.MASCOT_DIR / "outline_light" / f"mascot_outline_light_{expr}.svg").read_text()
    contour_ds = re.findall(r'<path d="([^"]+)" fill="#FFFFFF"', raw)
    m_face = re.search(
        r'<g transform="translate\(147\.71,164\.10\) scale\(67\.5840\)">(.*?)</g>',
        raw, flags=re.DOTALL,
    )
    face_inner = m_face.group(1).replace("#000000", face_col) if m_face else ""
    layers: list[str] = []
    if halo_col:
        sw_halo = (rim_w * 2.0) + (halo_w * 2.0)
        for d in contour_ds:
            layers.append(f'<path d="{d}" fill="none" stroke="{halo_col}" stroke-width="{sw_halo:.2f}" stroke-linejoin="round"/>')
    if rim_col and rim_w > 0:
        sw_rim = rim_w * 2.0
        for d in contour_ds:
            layers.append(f'<path d="{d}" fill="none" stroke="{rim_col}" stroke-width="{sw_rim:.2f}" stroke-linejoin="round"/>')
    for d in contour_ds:
        layers.append(f'<path d="{d}" fill="{body_col}"/>')
    # face group with occasional >_ blink
    layers.append(
        '<g transform="translate(147.71,164.10) scale(67.5840)">'
        '<g>'
        '<animateTransform attributeName="transform" type="scale" '
        'values="1 1;1 1;1 0.12;1 1;1 1" keyTimes="0;0.8;0.86;0.9;1" '
        'dur="5.2s" repeatCount="indefinite"/>'
        f'{face_inner}'
        '</g></g>'
    )
    sc = size / 320.0
    return (
        f'<g transform="translate({cx:.2f},{cy:.2f}) scale({sc:.6f}) translate(-160,-160)">\n    '
        + "\n    ".join(layers)
        + "\n  </g>"
    )


def glyph(kind: str, color: str) -> str:
    """Small code glyph centered at 0,0 for the orbiting PFP-style ring."""
    if kind == "code":
        inner = (
            f'<path d="M -18,-20 L -34,0 L -18,20" fill="none" stroke="{color}" stroke-width="6.5" stroke-linecap="square"/>'
            f'<line x1="-5" y1="22" x2="7" y2="-22" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M 18,-20 L 34,0 L 18,20" fill="none" stroke="{color}" stroke-width="6.5" stroke-linecap="square"/>'
        )
    elif kind == "braces":
        inner = (
            f'<path d="M -10,-24 C -19,-24 -17,-9 -24,-2 L -24,2 C -17,9 -19,24 -10,24" fill="none" stroke="{color}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="M 10,-24 C 19,-24 17,-9 24,-2 L 24,2 C 17,9 19,24 10,24" fill="none" stroke="{color}" stroke-width="6.5" stroke-linecap="round"/>'
        )
    elif kind == "term":
        inner = (
            f'<rect x="-28" y="-22" width="56" height="44" rx="7" fill="none" stroke="{color}" stroke-width="6"/>'
            f'<path d="M -13,-5 L -1,4 L -13,13" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="square"/>'
            f'<line x1="3" y1="13" x2="15" y2="13" stroke="{color}" stroke-width="6" stroke-linecap="square"/>'
        )
    elif kind == "hash":
        inner = (
            f'<line x1="-14" y1="-22" x2="-6" y2="22" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="8" y1="-22" x2="16" y2="22" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="-24" y1="-8" x2="24" y2="-8" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="-24" y1="10" x2="24" y2="10" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
        )
    elif kind == "brackets":
        inner = (
            f'<path d="M -12,-24 H -24 V 24 H -12" fill="none" stroke="{color}" stroke-width="6.5" stroke-linecap="square"/>'
            f'<path d="M 12,-24 H 24 V 24 H 12" fill="none" stroke="{color}" stroke-width="6.5" stroke-linecap="square"/>'
        )
    elif kind == "slash":
        inner = (
            f'<line x1="-16" y1="20" x2="-2" y2="-20" stroke="{color}" stroke-width="7" stroke-linecap="round"/>'
            f'<line x1="4" y1="20" x2="18" y2="-20" stroke="{color}" stroke-width="7" stroke-linecap="round"/>'
        )
    else:
        inner = (
            f'<line x1="-22" y1="-14" x2="12" y2="-14" stroke="{color}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<line x1="-22" y1="0" x2="22" y2="0" stroke="{color}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<line x1="-8" y1="14" x2="22" y2="14" stroke="{color}" stroke-width="6.5" stroke-linecap="round"/>'
        )
    return inner


def orbit_glyphs(cx: float, cy: float, radius: float, color: str, *, opacity: float = 0.55) -> str:
    kinds = ["code", "braces", "term", "hash", "brackets", "slash", "bars"]
    parts = [
        f'<circle r="{radius:.1f}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="4 9" opacity="{opacity * 0.55:.2f}"/>'
    ]
    for i, kind in enumerate(kinds):
        ang = -math.pi / 2 + i * (2 * math.pi / len(kinds))
        gx, gy = math.cos(ang) * radius, math.sin(ang) * radius
        parts.append(
            f'<g transform="translate({gx:.1f},{gy:.1f}) rotate({math.degrees(ang) + 90:.1f}) scale(0.42)" opacity="{opacity:.2f}">'
            f'{glyph(kind, color)}</g>'
        )
    return f'''<g transform="translate({cx:.2f},{cy:.2f})">
  <g>
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="34s" repeatCount="indefinite"/>
    {"".join(parts)}
  </g>
</g>'''


def build(mode: str) -> str:
    is_indigo = mode == "indigo"
    if is_indigo:
        bg = INDIGO
        ink = COTTON
        ink_soft = MUTED_INDIGO
        ink_muted = COTTON
        headline_col = COTTON
        kicker_col = COTTON
        sub_col = "#D9D2F2"
        stage_fill = INDIGO_DEEP
        glyph_col = COTTON
        glyph_op = 0.055
        accent = SAFFRON
    else:
        bg = COTTON
        ink = INDIGO
        ink_soft = MUTED_INDIGO
        ink_muted = MUTED_INDIGO
        headline_col = INDIGO_DEEP
        kicker_col = INDIGO
        sub_col = MUTED_INDIGO
        stage_fill = SAFFRON
        glyph_col = INDIGO
        glyph_op = 0.042
        accent = SAFFRON

    # --- left copy ---
    lockup_svg, lockup_h = BK.embed_lockup(
        "V1", 66.0, 24.0, 286.0, ink_col=ink, accent_col=SAFFRON, include_tier3=True
    )
    kicker_svg, _ = BK.svg_text(
        70.0, 151.0, KICKER, family="scp", weight=700, size=15.0, fill=kicker_col, tracking=0.8
    )
    head_parts = []
    head_y = 196.0
    for i, line in enumerate(HEAD_LINES):
        t_svg, _ = BK.svg_text(
            66.0, head_y + i * 47.0, line, family="archivo", weight=900, size=43.0,
            fill=headline_col, tracking=-0.8,
        )
        head_parts.append(t_svg)
    wave_y = 281.0
    wave_svg = BK.wave_path_svg(
        66.0, 1016.0, wave_y, 5.2, 46.0, stroke=SAFFRON, stroke_width=4.0, fade_end=True
    )
    # moving highlight bead along the wave
    shimmer_svg = f'''<g opacity="0.95">
  <path d="M 66,{wave_y} H 620" fill="none" stroke="{COTTON if is_indigo else WHITE}" stroke-width="4" stroke-linecap="round" stroke-dasharray="18 560" opacity="0.7">
    <animate attributeName="stroke-dashoffset" from="620" to="-500" dur="4.8s" repeatCount="indefinite"/>
  </path>
</g>'''
    sub_svg, _ = BK.svg_text(
        68.0, 313.0, SUB_LINE, family="archivo", weight=500, size=17.5, fill=sub_col, tracking=-0.1
    )

    # --- chips ---
    chips_def = [("Mobile Apps", True), ("Next.js & SEO", False), ("M3 Motion", False), ("Applied AI", False), ("rythamo.qzz.io", True)]
    chips_svg: list[str] = []
    cx = 68.0
    cy_chip = 331.0
    for label, primary in chips_def:
        if is_indigo:
            if label == "Mobile Apps":
                b_svg, w = chip(cx, cy_chip, label, bg=SAFFRON, fg=INDIGO_DEEP, font_size=15.5, weight=800)
            elif label == "rythamo.qzz.io":
                b_svg, w = chip(cx, cy_chip, label, bg=COTTON, fg=INDIGO_DEEP, font_size=15.0, family="scp", weight=700, flipped=True)
            else:
                b_svg, w = chip(cx, cy_chip, label, bg="none", fg=COTTON, border=SAFFRON, border_opacity=0.7, font_size=15.5, weight=800)
        else:
            if label == "Mobile Apps":
                b_svg, w = chip(cx, cy_chip, label, bg=INDIGO, fg=COTTON, font_size=15.5, weight=800)
            elif label == "rythamo.qzz.io":
                b_svg, w = chip(cx, cy_chip, label, bg=SAFFRON, fg=INDIGO_DEEP, font_size=15.0, family="scp", weight=700, flipped=True)
            else:
                b_svg, w = chip(cx, cy_chip, label, bg="none", fg=INDIGO_DEEP, border=INDIGO, border_opacity=0.55, font_size=15.5, weight=800)
        chips_svg.append(b_svg)
        cx += w + 9.0

    # --- right expressive stage ---
    if is_indigo:
        # Deep-indigo slanted panel bleeding off the right edge
        panel_d = "M 1160,0 H 1600 V 400 H 1084 Z"
        right_defs = f'''<clipPath id="stageClip"><path d="{panel_d}"/></clipPath>'''
        right_bg = f'''<path d="{panel_d}" fill="{INDIGO_DEEP}"/>
  <line x1="1158" y1="0" x2="1082" y2="400" stroke="{SAFFRON}" stroke-width="3.5" opacity="0.72"/>'''
        stage_cx, stage_cy = 1352.0, 150.0
        # rotating outlined M3 Flower + inner burst
        stage_shapes = f'''
  <g transform="translate({stage_cx},{stage_cy})">
    <g opacity="0.55">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="46s" repeatCount="indefinite"/>
      <g transform="scale(0.96)">{glyph_placeholder("Flower", 326.0, SAFFRON, 0.52, 2.6)}</g>
    </g>
    <g opacity="0.35">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="34s" repeatCount="indefinite"/>
      <g transform="scale(0.84)">{glyph_placeholder("SoftBurst", 250.0, SAFFRON, 0.30, 0)}</g>
    </g>
  </g>'''
        mascot = animated_mascot(
            "rhythm", stage_cx, stage_cy - 2, 232.0,
            body_col=WHITE, rim_col=INK_HALO, face_col=INDIGO, halo_col=None, rim_w=7.5,
        )
        orbit = orbit_glyphs(stage_cx, stage_cy, 127.0, COTTON, opacity=0.62)
        label1, _ = BK.svg_text(stage_cx, 330.0, "@RYTHAMO8055 · OPEN SOURCE", family="scp", weight=700, size=14.5, fill=COTTON, anchor="center", tracking=0.7)
        label2, _ = BK.svg_text(stage_cx, 356.0, "Flutter · Next.js · FastAPI · M3", family="archivo", weight=700, size=17.0, fill="#D9D2F2", anchor="center")
        # rotated glyph decoration inside panel
        panel_glyph = f'<g opacity="0.4" clip-path="url(#stageClip)">{BK.pfp_glyph_field(W, H, COTTON, opacity=0.055, step=125.0, scale=0.62)}</g>'
        right_svg = f'''{right_bg}
  <g clip-path="url(#stageClip)">
    {panel_glyph}
    {stage_shapes}
    {orbit}
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0; 0 -7; 0 0" dur="3.6s" repeatCount="indefinite"/>
      {mascot}
    </g>
    {label1}
    {label2}
  </g>'''
    else:
        # Saffron M3 expressive card (like the official GitHub Khadi banner)
        rx0, ry0, rw, rh = 1112.0, 28.0, 456.0, 344.0
        r_sm, r_lg = 22.0, 58.0
        card_d = (
            f"M {rx0 + r_sm},{ry0} H {rx0 + rw - r_lg} Q {rx0 + rw},{ry0} {rx0 + rw},{ry0 + r_lg} "
            f"V {ry0 + rh - r_sm} Q {rx0 + rw},{ry0 + rh} {rx0 + rw - r_sm},{ry0 + rh} "
            f"H {rx0 + r_lg} Q {rx0},{ry0 + rh} {rx0},{ry0 + rh - r_lg} "
            f"V {ry0 + r_sm} Q {rx0},{ry0} {rx0 + r_sm},{ry0} Z"
        )
        right_defs = f'''<clipPath id="saffClip"><path d="{card_d}"/></clipPath>'''
        stage_cx, stage_cy = rx0 + rw / 2.0, 158.0
        right_bg = f'<path d="{card_d}" fill="{SAFFRON}" stroke="{INDIGO_DEEP}" stroke-width="3"/>'
        stage_shapes = f'''
  <g clip-path="url(#saffClip)">
    <g opacity="0.22">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="54s" repeatCount="indefinite"/>
      <g transform="translate({stage_cx},{stage_cy})">{glyph_placeholder("SoftBurst", 310.0, WHITE, 1.0, 0)}</g>
    </g>
  </g>'''
        mascot = animated_mascot(
            "rhythm", stage_cx, stage_cy - 4, 232.0,
            body_col=INDIGO_DEEP, rim_col=INDIGO_DEEP, face_col=COTTON, halo_col=WHITE, rim_w=7.0, halo_w=17.0,
        )
        orbit = orbit_glyphs(stage_cx, stage_cy, 126.0, INDIGO_DEEP, opacity=0.45)
        label1, _ = BK.svg_text(stage_cx, 326.0, "@RYTHAMO8055 · OPEN SOURCE", family="scp", weight=700, size=15.0, fill=INDIGO_DEEP, anchor="center", tracking=0.7)
        label2, _ = BK.svg_text(stage_cx, 352.0, "Flutter · Next.js · FastAPI · M3", family="archivo", weight=800, size=17.5, fill=INDIGO_DEEP, anchor="center")
        right_svg = f'''{right_bg}
  {stage_shapes}
  {orbit}
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -7; 0 0" dur="3.6s" repeatCount="indefinite"/>
    {mascot}
  </g>
  {label1}
  {label2}'''

    glyph_bg = BK.pfp_glyph_field(W, H, glyph_col, opacity=glyph_op, step=128.0, scale=0.64)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(W)} {int(H)}" width="{int(W)}" height="{int(H)}" role="img" aria-label="Rythamo Studio — Software &amp; App Engineering. Open M3 kits, kinetic web systems &amp; shipped apps.">
  <defs>
    <clipPath id="frameClip"><rect width="{int(W)}" height="{int(H)}"/></clipPath>
    {right_defs}
    <style>
      #cli-cursor {{ animation: cliBlink 2.3s steps(1, end) infinite; }}
      @keyframes cliBlink {{ 0%, 58% {{ opacity: 1; }} 59%, 100% {{ opacity: 0.18; }} }}
    </style>
  </defs>
  <g clip-path="url(#frameClip)">
    <rect width="{int(W)}" height="{int(H)}" fill="{bg}"/>
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0; 22 -8; 0 0; -18 7; 0 0" dur="19s" repeatCount="indefinite"/>
      {glyph_bg}
    </g>
    {right_svg}
    {lockup_svg}
    {kicker_svg}
    {"".join(head_parts)}
    {wave_svg}
    {shimmer_svg}
    {sub_svg}
    {"".join(chips_svg)}
  </g>
</svg>
'''


def glyph_placeholder(shape_name: str, size: float, color: str, opacity: float, stroke_width: float) -> str:
    """M3 shape centered at 0,0, used inside translated/animated groups."""
    d = BK.m3_shapes.get_m3_shape(shape_name).to_svg_path()
    sc = size / 100.0
    if stroke_width > 0:
        sw = stroke_width / sc
        return (
            f'<g transform="scale({sc:.5f})"><path d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{sw:.3f}" stroke-linejoin="round" opacity="{opacity}"/></g>'
        )
    return f'<g transform="scale({sc:.5f})"><path d="{d}" fill="{color}" opacity="{opacity}"/></g>'


def main() -> None:
    for mode, name in (("indigo", "rythamo-brand-indigo.svg"), ("khadi", "rythamo-brand-khadi.svg")):
        svg = build(mode)
        out = HERE / name
        out.write_text(svg, encoding="utf-8")
        print(name, out.stat().st_size, "bytes")
    board = build_brand_board()
    out = HERE / "rythamo-brand-system.svg"
    out.write_text(board, encoding="utf-8")
    print(out.name, out.stat().st_size, "bytes")




def build_brand_board() -> str:
    """Compact official brand system board: monogram / mascot / locked palette + tagline."""
    BW, BH = 1600.0, 360.0
    cards = [(24.0, 500.0), (541.0, 500.0), (1058.0, 500.0)]
    cy0, ch = 22.0, 316.0

    def card_bg(x: float, w: float, fill: str, stroke: str | None = None, r: float = 24.0) -> str:
        st = f' stroke="{stroke}" stroke-width="2"' if stroke else ""
        return f'<rect x="{x}" y="{cy0}" width="{w}" height="{ch}" rx="{r}" fill="{fill}"{st}/>'

    # --- card 1: official 05A monogram ---
    x1, w1 = cards[0]
    monogram = BK.embed_05a_monogram(x1 + w1 / 2.0, cy0 + 146.0, 158.0, COTTON)
    k1, _ = BK.svg_text(x1 + 24.0, cy0 + 38.0, "[ 05A MONOGRAM ]", family="scp", weight=700, size=13.5, fill=COTTON, tracking=1.0, opacity=0.8)
    b1, _ = BK.svg_text(x1 + 24.0, cy0 + 268.0, "Spur-free R + curved-tail y", family="archivo", weight=700, size=19.0, fill=COTTON)
    s1, _ = BK.svg_text(x1 + 24.0, cy0 + 292.0, "NAKED · UNFRAMED · MIN 16PX", family="scp", weight=700, size=11.5, fill=SAFFRON, tracking=0.9)
    c1 = (
        f'<g>{card_bg(x1, w1, INDIGO)}{monogram}{k1}{b1}{s1}'
        f'<path d="M {x1+24},{cy0+22} h -0 v 0" fill="none"/></g>'
    )

    # --- card 2: animated Pushpa-CLI mascot ---
    x2, w2 = cards[1]
    mcx, mcy = x2 + w2 / 2.0, cy0 + 145.0
    k2, _ = BK.svg_text(x2 + 24.0, cy0 + 38.0, "[ BRAND MASCOT ]", family="scp", weight=700, size=13.5, fill=INDIGO_DEEP, tracking=1.0, opacity=0.85)
    b2, _ = BK.svg_text(x2 + 24.0, cy0 + 268.0, "Pushpa-CLI · Flower × { >_ }", family="archivo", weight=800, size=18.0, fill=INDIGO_DEEP)
    s2, _ = BK.svg_text(x2 + 24.0, cy0 + 292.0, "SOFT BURST HALO · CLI PROMPT FACE", family="scp", weight=700, size=11.5, fill=INDIGO_DEEP, tracking=0.8, opacity=0.72)
    burst = glyph_placeholder("SoftBurst", 292.0, WHITE, 0.24, 0)
    mascot2 = animated_mascot(
        "rhythm", mcx, mcy - 2, 190.0,
        body_col=INDIGO_DEEP, rim_col=INDIGO_DEEP, face_col=COTTON, halo_col=WHITE, rim_w=6.5, halo_w=14.0,
    )
    orbit2 = orbit_glyphs(mcx, mcy, 94.0, INDIGO_DEEP, opacity=0.30)
    c2 = f'''<g>{card_bg(x2, w2, SAFFRON)}</g>
  <g clip-path="url(#systemCard2)">
    <g transform="translate({mcx},{mcy})">
      <g opacity="0.24"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="50s" repeatCount="indefinite"/>{burst}</g>
    </g>
    {orbit2}
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0; 0 -6; 0 0" dur="3.6s" repeatCount="indefinite"/>
      {mascot2}
    </g>
  </g>
  {k2}{b2}{s2}'''

    # --- card 3: locked palette + tagline ---
    x3, w3 = cards[2]
    k3, _ = BK.svg_text(x3 + 24.0, cy0 + 38.0, "[ LOCKED SOLAR SHOCK · 60 · 30 · 10 ]", family="scp", weight=700, size=13.0, fill=INDIGO, tracking=0.9)
    bar_x, bar_y, bar_h, bar_w = x3 + 24.0, cy0 + 62.0, 88.0, w3 - 48.0
    w_indigo, w_khadi = bar_w * 0.60, bar_w * 0.30
    w_saffron = bar_w - w_indigo - w_khadi
    bars = f'''
  <rect x="{bar_x}" y="{bar_y}" width="{w_indigo:.1f}" height="{bar_h}" rx="14" fill="{INDIGO}"/>
  <rect x="{bar_x + w_indigo:.1f}" y="{bar_y}" width="{w_khadi:.1f}" height="{bar_h}" fill="{COTTON_TONAL}"/>
  <rect x="{bar_x + w_indigo + w_khadi:.1f}" y="{bar_y}" width="{w_saffron:.1f}" height="{bar_h}" rx="14" fill="{SAFFRON}"/>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w:.1f}" height="{bar_h}" rx="14" fill="none" stroke="{INDIGO}" stroke-opacity="0.25" stroke-width="1.5"/>'''
    # labels for swatches
    def sw_label(cx: float, pct: str, name: str, hexv: str, col: str) -> str:
        t1, _ = BK.svg_text(cx, bar_y + bar_h + 24.0, pct, family="scp", weight=700, size=14.0, fill=INDIGO_DEEP, anchor="center")
        t2, _ = BK.svg_text(cx, bar_y + bar_h + 43.0, name, family="archivo", weight=700, size=14.0, fill=INDIGO_DEEP, anchor="center")
        t3, _ = BK.svg_text(cx, bar_y + bar_h + 60.0, hexv, family="scp", weight=600, size=11.5, fill=MUTED_INDIGO, anchor="center", tracking=0.4)
        return t1 + t2 + t3

    sw = (
        sw_label(bar_x + w_indigo / 2.0, "60%", "Indigo Night", "#2329A8", INDIGO)
        + sw_label(bar_x + w_indigo + w_khadi / 2.0, "30%", "Khadi Cotton", "#F2E7E1", COTTON)
        + sw_label(bar_x + w_indigo + w_khadi + w_saffron / 2.0, "10%", "Saffron", "#FF9B29", SAFFRON)
    )
    tag1, _ = BK.svg_text(x3 + 24.0, cy0 + 252.0, "Software in rhythm", family="archivo", weight=800, size=26.0, fill=INDIGO_DEEP, tracking=-0.4)
    tag2, _ = BK.svg_text(x3 + 24.0, cy0 + 284.0, "with your customers.", family="archivo", weight=800, size=26.0, fill=INDIGO_DEEP, tracking=-0.4)
    wave3 = BK.wave_path_svg(x3 + 24.0, x3 + w3 - 24.0, cy0 + 300.0, 2.6, 38.0, stroke=SAFFRON, stroke_width=3.2, fade_end=False)
    c3 = f'<g>{card_bg(x3, w3, COTTON, stroke=INDIGO, r=24.0)}{k3}{bars}{sw}{tag1}{tag2}{wave3}</g>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(BW)} {int(BH)}" width="{int(BW)}" height="{int(BH)}" role="img" aria-label="Rythamo Studio brand system: 05A monogram, Pushpa-CLI mascot, locked Indigo Khadi Saffron palette and tagline">
  <defs>
    <clipPath id="systemFrame"><rect width="{int(BW)}" height="{int(BH)}" rx="28"/></clipPath>
    <clipPath id="systemCard2"><rect x="{x2}" y="{cy0}" width="{w2}" height="{ch}" rx="24"/></clipPath>
  </defs>
  <g clip-path="url(#systemFrame)">
    <rect width="{int(BW)}" height="{int(BH)}" fill="{INDIGO_DEEP}"/>
    <g opacity="0.5">{BK.pfp_glyph_field(BW, BH, COTTON, opacity=0.035, step=138.0, scale=0.58)}</g>
    {c1}
    {c2}
    {c3}
  </g>
</svg>
'''


if __name__ == "__main__":
    main()
