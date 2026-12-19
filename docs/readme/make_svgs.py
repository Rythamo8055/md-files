#!/usr/bin/env python3
"""Generate the local animated SVGs used by README-visuals.md.

Run:  python3 docs/readme/make_svgs.py
Outputs: banner-light.svg, banner-dark.svg, flow.svg (next to this script).
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"


def qr_rects(x: int, y: int, cell: int = 5) -> str:
    """A deterministic, QR-looking 7x7 pattern with finder squares."""
    # 7x7 module bits (simple deterministic pattern)
    bits = [
        "1110111",
        "1000101",
        "1011101",
        "0010100",
        "1011011",
        "1000101",
        "1110111",
    ]
    out = []
    # white QR tile
    out.append(f'<rect x="{x-4}" y="{y-4}" width="{7*cell+8}" height="{7*cell+8}" rx="6" fill="#ffffff"/>')
    for r, row in enumerate(bits):
        for c, ch in enumerate(row):
            if ch == "1":
                out.append(
                    f'<rect x="{x + c*cell}" y="{y + r*cell}" width="{cell}" height="{cell}" fill="#2a1510"/>'
                )
    return "".join(out)


def banner(palette: str) -> str:
    if palette == "dark":
        bg1, bg2, stroke = "#1c120f", "#2a1712", "#3b261d"
        text, muted, pillbg, pilltext = "#fff7ec", "#c9ab9b", "rgba(255,247,236,.09)", "#ffe3c4"
        chipbg, chiptext = "rgba(255,247,236,.08)", "#f3dfd1"
        berry, peach, pink = "#ff93a3", "#ffb98a", "#ff8fa3"
        card1, card2 = "#40231b", "#180c08"
        floatbg, floatstroke, floattext, floatsub = "#fff8ee", "#3b261d", "#3b261d", "#8b6f62"
        grid_op = ".14"
    else:
        bg1, bg2, stroke = "#fff8ee", "#ffe7d2", "#efddcd"
        text, muted, pillbg, pilltext = "#3b261d", "#826254", "#ffe1c4", "#6b4a3c"
        chipbg, chiptext = "rgba(90,58,46,.07)", "#5a3a2e"
        berry, peach, pink = "#c94c5e", "#e8a066", "#f3a7b6"
        card1, card2 = "#5a3a2e", "#2a1610"
        floatbg, floatstroke, floattext, floatsub = "#fffdf8", "#e7d6c7", "#3b261d", "#8b6f62"
        grid_op = ".10"

    qr = qr_rects(1030, 194)
    # Dot grid pattern
    dots = "".join(
        f'<circle cx="{760 + i*24}" cy="{30 + j*24}" r="1.6" fill="{berry}" opacity="{grid_op}"/>'
        for i in range(0, 10)
        for j in range(0, 10)
    )
    chips = [("📣", "Pitch page"), ("📲", "Join flow"), ("🧑‍🍳", "Staff counter"), ("📊", "Owner console")]
    chip_svg = []
    cx = 66
    for ico, label in chips:
        w = 18 + len(label) * 7.4 + 24
        chip_svg.append(
            f'<g transform="translate({cx:.1f},258)">'
            f'<rect width="{w:.1f}" height="28" rx="14" fill="{chipbg}"/>'
            f'<text x="12" y="19" font-family="{SANS}" font-size="15">{ico}</text>'
            f'<text x="32" y="19" font-family="{SANS}" font-size="11" font-weight="700" fill="{chiptext}">{escape(label)}</text>'
            f"</g>"
        )
        cx += w + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="Rythamo Shops — one loyalty card, every shop">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/>
    </linearGradient>
    <radialGradient id="glow1" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="{peach}" stop-opacity=".65"/><stop offset="1" stop-color="{peach}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="{pink}" stop-opacity=".62"/><stop offset="1" stop-color="{pink}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pass" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{card1}"/><stop offset="1" stop-color="{card2}"/>
    </linearGradient>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="170%">
      <feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#2a1510" flood-opacity=".22"/>
    </filter>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="170%">
      <feDropShadow dx="0" dy="5" stdDeviation="7" flood-color="#2a1510" flood-opacity=".15"/>
    </filter>
    <clipPath id="frame"><rect width="1200" height="300" rx="26"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="1200" height="300" fill="url(#bg)"/>
    <circle cx="1050" cy="60" r="260" fill="url(#glow2)"/>
    <circle cx="720" cy="270" r="230" fill="url(#glow1)"/>
    {dots}

    <!-- dashed orbit behind the pass -->
    <g transform="translate(960,152)">
      <circle r="162" fill="none" stroke="{berry}" stroke-opacity=".22" stroke-width="2" stroke-dasharray="6 10">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="36s" repeatCount="indefinite"/>
      </circle>
    </g>
    <circle cx="820" cy="54" r="5" fill="{berry}" opacity=".7">
      <animate attributeName="opacity" values=".2;.9;.2" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="1146" cy="250" r="7" fill="{peach}" opacity=".8">
      <animate attributeName="opacity" values=".9;.25;.9" dur="4.1s" repeatCount="indefinite"/>
    </circle>
    <text x="820" y="274" font-family="{SANS}" font-size="22" fill="{berry}" opacity=".55">✦</text>
    <text x="1140" y="60" font-family="{SANS}" font-size="18" fill="{peach}" opacity=".8">✦</text>

    <!-- copy -->
    <rect x="64" y="48" width="354" height="30" rx="15" fill="{pillbg}"/>
    <circle cx="82" cy="63" r="4" fill="{berry}">
      <animate attributeName="opacity" values="1;.35;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="95" y="67" font-family="{SANS}" font-size="10.5" font-weight="700" letter-spacing="1.5" fill="{pilltext}">GOOGLE WALLET LOYALTY · NO CUSTOMER APP</text>

    <text x="62" y="136" font-family="{SANS}" font-size="57" font-weight="800" letter-spacing="-2.6" fill="{text}">One loyalty card.</text>
    <text x="62" y="198" font-family="{SERIF}" font-size="62" font-style="italic" font-weight="700" letter-spacing="-1.5" fill="{berry}">Every shop.</text>
    <text x="66" y="236" font-family="{SANS}" font-size="15.5" fill="{muted}">Rythamo Shops — loyalty that lives in the wallet, for every local shop.</text>
    {"".join(chip_svg)}

    <!-- wallet pass -->
    <g transform="rotate(-4 966 152)" filter="url(#shadow)">
      <rect x="822" y="56" width="292" height="196" rx="25" fill="url(#pass)"/>
      <g transform="translate(846,78)">
        <rect width="40" height="40" rx="12" fill="{peach}"/>
        <text x="20" y="28" text-anchor="middle" font-family="{SANS}" font-size="21">🍰</text>
        <text x="52" y="18" font-family="{SANS}" font-size="14" font-weight="700" fill="#ffffff">Your Shop Rewards</text>
        <text x="52" y="34" font-family="{SANS}" font-size="9.5" fill="#ffffff" opacity=".68">Loyalty card · Google Wallet</text>
      </g>
      <text x="846" y="164" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="-2" fill="#ffffff">120</text>
      <text x="920" y="164" font-family="{SANS}" font-size="12" font-weight="600" fill="#ffffff" opacity=".72">points</text>
      <rect x="846" y="178" width="58" height="23" rx="11.5" fill="#ffffff" fill-opacity=".14"/>
      <text x="875" y="194" text-anchor="middle" font-family="{SANS}" font-size="10" font-weight="700" fill="#ffffff">🏅 Silver</text>
      <rect x="910" y="178" width="64" height="23" rx="11.5" fill="#ffffff" fill-opacity=".14"/>
      <text x="942" y="194" text-anchor="middle" font-family="{SANS}" font-size="10" font-weight="700" fill="#ffffff">12 visits</text>
      <line x1="846" y1="210" x2="1008" y2="210" stroke="#ffffff" stroke-opacity=".26" stroke-dasharray="4 5"/>
      <text x="846" y="224" font-family="{SANS}" font-size="8.5" fill="#ffffff" opacity=".64" letter-spacing=".8">NEXT REWARD</text>
      <text x="846" y="239" font-family="{SANS}" font-size="10.5" font-weight="700" fill="#ffffff">130 pts → free coffee</text>
      {qr}
    </g>

    <!-- floating notification card -->
    <g filter="url(#soft)">
      <g>
        <animateTransform attributeName="transform" type="translate" values="0 0; 0 -7; 0 0" dur="4.6s" repeatCount="indefinite"/>
        <rect x="936" y="10" width="238" height="62" rx="15" fill="{floatbg}" stroke="{floatstroke}" stroke-width="1.5"/>
        <text x="953" y="34" font-family="{SANS}" font-size="15">🔔</text>
        <text x="977" y="33" font-family="{SANS}" font-size="10" font-weight="800" letter-spacing=".8" fill="{berry}">LOCK-SCREEN OFFER</text>
        <text x="953" y="51" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{floattext}">Surplus brownies out now</text>
        <text x="953" y="64" font-family="{SANS}" font-size="10" fill="{floatsub}">15% off till 6pm · sent to all members</text>
      </g>
    </g>

    <!-- floating dashboard chip -->
    <g filter="url(#soft)">
      <g>
        <animateTransform attributeName="transform" type="translate" values="0 0; 0 7; 0 0" dur="5.2s" repeatCount="indefinite"/>
        <rect x="770" y="244" width="202" height="46" rx="14" fill="{floatbg}" stroke="{floatstroke}" stroke-width="1.5"/>
        <text x="785" y="264" font-family="{SANS}" font-size="14">📊</text>
        <text x="806" y="263" font-family="{SANS}" font-size="11" font-weight="800" fill="{floattext}">48 members · 31% repeat</text>
        <text x="806" y="278" font-family="{SANS}" font-size="9.5" fill="{floatsub}">Owner dashboard · live pulse</text>
      </g>
    </g>
  </g>
  <rect x="1" y="1" width="1198" height="298" rx="25" fill="none" stroke="{stroke}" stroke-width="2"/>
</svg>
'''


def flow_svg() -> str:
    # Node helper
    def node(x, y, w, h, fill, stroke, title, sub, icon, title_fill, sub_fill, stroke_w=1.5):
        return f'''
    <g>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}"/>
      <rect x="{x+14}" y="{y+14}" width="34" height="34" rx="11" fill="#ffffff" fill-opacity=".75"/>
      <text x="{x+31}" y="{y+37}" text-anchor="middle" font-family="{SANS}" font-size="17">{icon}</text>
      <text x="{x+58}" y="{y+29}" font-family="{SANS}" font-size="13.5" font-weight="800" fill="{title_fill}">{escape(title)}</text>
      <text x="{x+58}" y="{y+46}" font-family="{SANS}" font-size="10.5" fill="{sub_fill}">{escape(sub)}</text>
    </g>'''

    # Animated dashed arrow line (horizontal)
    def harrow(x1, x2, y, color):
        return f'''
    <g>
      <line x1="{x1}" y1="{y}" x2="{x2-8}" y2="{y}" stroke="{color}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="7 7">
        <animate attributeName="stroke-dashoffset" from="0" to="-28" dur="1.1s" repeatCount="indefinite"/>
      </line>
      <path d="M{x2-9} {y-6} L{x2} {y} L{x2-9} {y+6} Z" fill="{color}"/>
      <circle r="4" fill="{color}">
        <animateMotion dur="1.9s" repeatCount="indefinite" path="M{x1},{y} L{x2-4},{y}"/>
        <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.8;1" dur="1.9s" repeatCount="indefinite"/>
      </circle>
    </g>'''

    def varrow(x, y1, y2, color):
        return f'''
    <g>
      <line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-8}" stroke="{color}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="7 7">
        <animate attributeName="stroke-dashoffset" from="0" to="-28" dur="1.1s" repeatCount="indefinite"/>
      </line>
      <path d="M{x-6} {y2-9} L{x} {y2} L{x+6} {y2-9} Z" fill="{color}"/>
    </g>'''

    # palette
    cream, paper, ink, muted, line = "#fff6ea", "#fffdf8", "#3b261d", "#8b6f62", "#e8d6c6"
    berry, peach, pink, mint, gold = "#c94c5e", "#ffe1c4", "#f7c7d0", "#cfe8d0", "#f5cf72"
    dark1, dark2 = "#4a2d23", "#2a1610"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 470" width="1200" height="470" role="img" aria-label="Animated Rythamo Shops flow: counter QR to join page to Wallet pass, plus staff counter, platform core and owner console">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff8ee"/><stop offset="1" stop-color="#ffe9d6"/>
    </linearGradient>
    <linearGradient id="core" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{dark1}"/><stop offset="1" stop-color="{dark2}"/>
    </linearGradient>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#3b261d" flood-opacity=".12"/>
    </filter>
  </defs>

  <rect x="1" y="1" width="1198" height="468" rx="26" fill="url(#bg)" stroke="{line}" stroke-width="2"/>

  <!-- heading -->
  <rect x="48" y="26" width="112" height="26" rx="13" fill="{peach}"/>
  <text x="104" y="43" text-anchor="middle" font-family="{SANS}" font-size="10" font-weight="800" letter-spacing="1.4" fill="#6b4a3c">THE LOOP</text>
  <text x="176" y="45" font-family="{SANS}" font-size="21" font-weight="800" letter-spacing="-.6" fill="{ink}">Scan <tspan fill="{berry}">→</tspan> Save <tspan fill="{berry}">→</tspan> Earn <tspan fill="{berry}">→</tspan> Return</text>
  <text x="1152" y="44" text-anchor="end" font-family="{SANS}" font-size="11" font-weight="700" fill="{muted}">ONE ISSUER · ONE PLATFORM · EVERY SHOP</text>

  <!-- top journey -->
  <g filter="url(#soft)">
    {node(48, 78, 226, 86, paper, line, "Counter QR", "Customer scans /j/slug", "📲", ink, muted)}
    {node(328, 78, 226, 86, paper, line, "Join page", "Name + phone → member code", "📝", ink, muted)}
    {node(608, 78, 226, 86, "url(#core)", dark1, "Google Wallet pass", "LoyaltyObject · points · QR", "🪪", "#ffffff", "#d9c2b4")}
    {node(888, 78, 264, 86, "#fff0f2", "#f0c4cb", "Lock-screen offer", "Surplus / quiet-hour message", "🔔", ink, muted)}
  </g>
  {harrow(278, 324, 121, peach.replace("#ffe1c4", "#d9975b"))}
  {harrow(558, 604, 121, "#d9975b")}
  {harrow(838, 884, 121, berry)}

  <!-- bottom roles + core -->
  <g filter="url(#soft)">
    {node(48, 246, 226, 146, paper, line, "Staff counter", "/s/slug/staff · PIN", "🧑‍🍳", ink, muted)}
    <text x="64" y="320" font-family="{SANS}" font-size="11" fill="{muted}">• Scan pass or search member</text>
    <text x="64" y="340" font-family="{SANS}" font-size="11" fill="{muted}">• Add points &amp; visits</text>
    <text x="64" y="360" font-family="{SANS}" font-size="11" fill="{muted}">• Redeem rewards at the counter</text>

    {node(888, 246, 264, 146, paper, line, "Owner console", "/s/slug/admin · PIN", "📊", ink, muted)}
    <text x="904" y="320" font-family="{SANS}" font-size="11" fill="{muted}">• Members, repeat guests, 7-day pulse</text>
    <text x="904" y="340" font-family="{SANS}" font-size="11" fill="{muted}">• Edit brand, rewards, tiers, PINs</text>
    <text x="904" y="360" font-family="{SANS}" font-size="11" fill="{muted}">• Broadcast offers · export CSV</text>
  </g>

  <!-- core platform card -->
  <g filter="url(#soft)">
    <rect x="328" y="246" width="506" height="146" rx="21" fill="url(#core)"/>
    <text x="350" y="274" font-family="{SANS}" font-size="10" font-weight="800" letter-spacing="1.4" fill="{gold}">RYTHAMO SHOPS PLATFORM</text>
    <text x="350" y="296" font-family="{SANS}" font-size="16" font-weight="800" fill="#ffffff">Flask + SQLite · Google Wallet REST API</text>
    <g font-family="{SANS}" font-size="10.5" font-weight="700">
      <rect x="350" y="312" width="138" height="28" rx="14" fill="#ffffff" fill-opacity=".11"/>
      <text x="419" y="330" text-anchor="middle" fill="#fff7ec">🏪 Shops · LoyaltyClass</text>
      <rect x="496" y="312" width="150" height="28" rx="14" fill="#ffffff" fill-opacity=".11"/>
      <text x="571" y="330" text-anchor="middle" fill="#fff7ec">👥 Members · LoyaltyObject</text>
      <rect x="654" y="312" width="158" height="28" rx="14" fill="#ffffff" fill-opacity=".11"/>
      <text x="733" y="330" text-anchor="middle" fill="#fff7ec">📒 Ledger · Events · Log</text>
      <rect x="350" y="346" width="136" height="28" rx="14" fill="#ffffff" fill-opacity=".11"/>
      <text x="418" y="364" text-anchor="middle" fill="#fff7ec">🎯 Pitch · Leads</text>
      <rect x="350" y="346" width="0" height="0" fill="none"/>
    </g>
    <text x="500" y="364" font-family="{SANS}" font-size="10" fill="#d9c2b4">Settings sync patches the class + every member pass in parallel</text>
  </g>

  <!-- connectors bottom -->
  {harrow(278, 324, 318, "#d9975b")}
  {harrow(838, 884, 318, berry)}
  {varrow(441, 168, 240, "#d9975b")}
  {varrow(767, 168, 240, berry)}

  <!-- loop note -->
  <text x="66" y="430" font-family="{SANS}" font-size="10.5" font-weight="700" letter-spacing=".4" fill="{muted}">CUSTOMER LOOP: scan → join → save pass → staff adds points → return for rewards</text>
  <text x="1134" y="430" text-anchor="end" font-family="{SANS}" font-size="10.5" font-weight="700" fill="{muted}">OWNER LOOP: watch pulse → send offer → measure repeat guests</text>
</svg>
'''


def main() -> None:
    (HERE / "banner-light.svg").write_text(banner("light"), encoding="utf-8")
    (HERE / "banner-dark.svg").write_text(banner("dark"), encoding="utf-8")
    (HERE / "flow.svg").write_text(flow_svg(), encoding="utf-8")
    for name in ("banner-light.svg", "banner-dark.svg", "flow.svg"):
        print(name, (HERE / name).stat().st_size, "bytes")


if __name__ == "__main__":
    main()
