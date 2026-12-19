<!-- Edge-to-edge narrow animated cosmic pixel strip (1600x240, SMIL animated) -->
<p align="center">
  <img src="docs/readme/cosmic-strip.svg" alt="Pixel-art cosmic banner: a white pixel cat tumbles through a black starry sky past a crescent moon, ringed planet, spiral galaxy, shooting stars and a tiny flying saucer" width="100%">
</p>

<!-- Shields.io badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.15">
  <img src="https://img.shields.io/badge/Flask-3.x-111111?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/Google%20Wallet-Loyalty%20API-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Wallet Loyalty API">
  <img src="https://img.shields.io/badge/SQLite-local%20DB-0F80CC?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Cloudflare-quick%20tunnel-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare">
  <img src="https://img.shields.io/badge/status-prototype%20%C2%B7%20awaiting%20publish%20approval-F2C14E?style=for-the-badge" alt="Prototype status">
</p>

<p align="center">
  <b>One loyalty card. Every shop.</b><br>
  A multi-shop Google Wallet loyalty platform for bakeries, cafés and local shops —<br>
  customer passes, counter staff tools, owner console, settings sync and a pitch-to-pilot lead funnel.
</p>

<p align="center">
  <a href="#-see-it-in-action"><kbd>🎬 Watch the GIF demos</kbd></a>
  &nbsp;
  <a href="#-quick-start"><kbd>🚀 Quick start</kbd></a>
  &nbsp;
  <a href="#-readme-visual-toolkit"><kbd>🎨 README visual toolkit</kbd></a>
</p>

> [!WARNING]
> **Google Wallet test mode:** until Rythamo Studio's publishing access is approved, only test-account Google accounts can complete **Add to Google Wallet**, and lock-screen notifications only reach those test devices. Everything else — pitch page, lead inbox, join form, staff counter, owner console, settings sync, analytics and CSV export — works today.

> [!NOTE]
> **Demo brands:** Bake Cake and Cake Zone are fictional demo shops (Cake Zone uses placeholder stock images). Only use a real shop's logo, name and offers with their written permission.

---

## 🎬 See it in action

Real recordings from the running app — not static mockups. Click any GIF to open its source file.

<table>
<tr>
<td width="50%" align="center" valign="top">
  <a href="docs/readme/demo-join.gif"><img src="docs/readme/demo-join.gif" alt="Customer join flow: scan QR, fill the join form, get a Wallet pass" width="100%"></a>
  <br><br>
  <b>1 · Customer joins</b><br>
  <sub>Counter QR → branded join page → name + WhatsApp → unique <code>LoyaltyObject</code> + save QR.</sub>
</td>
<td width="50%" align="center" valign="top">
  <a href="docs/readme/demo-staff.gif"><img src="docs/readme/demo-staff.gif" alt="Staff counter: PIN login, search member, add points" width="100%"></a>
  <br><br>
  <b>2 · Staff adds points</b><br>
  <sub>PIN login → search a member (or scan QR / photo) → <code>+10 points</code> patches the Wallet pass live.</sub>
</td>
</tr>
</table>

<br>

<p align="center">
  <a href="docs/readme/demo-owner.gif"><img src="docs/readme/demo-owner.gif" alt="Owner console: stats, 7-day pulse, QR, broadcast composer and settings editor" width="100%"></a>
</p>
<p align="center">
  <b>3 · Owner console</b><br>
  <sub>Members, join-page views, repeat guests, 7-day pulse, broadcast templates and the settings editor that pushes changes to the Wallet class + every member pass.</sub>
</p>

---

## 🏪 Pitch page for shop owners

<p align="center">
  <img src="docs/readme/pitch-hero.png" alt="Rythamo Shops pitch page hero with example Wallet pass" width="100%">
</p>
<p align="center">
  <sub>One-page pitch at <code>/pitch</code> — outcomes, 3-step counter flow, free 30-day pilot, 3 packages, FAQ and a lead form that lands in the platform console with WhatsApp + status tracking.</sub>
</p>

---

## 🧭 How the loop works

<p align="center">
  <img src="docs/readme/flow.svg" alt="Animated flow: counter QR, join page, Google Wallet pass, lock-screen offer, staff counter, platform core and owner console" width="100%">
</p>

```mermaid
flowchart LR
    A["📲 Counter QR"] --> B["📝 Join page /j/slug"]
    B --> C["🪪 LoyaltyObject + save JWT"]
    C --> D["📱 Google Wallet pass"]
    D --> E["🧑‍🍳 Staff counter scans QR"]
    E --> F["📒 Ledger + Wallet patch"]
    F --> G["📊 Owner pulse + repeat guests"]
    G -->|"🔔 Lock-screen offer"| D

    H["🏪 Onboard shop /"] --> I["LoyaltyClass per shop"]
    I --> C
    J["🏷️ Pitch page /pitch"] --> K["📥 Leads inbox /"]
```

<details>
<summary><b>What the Mermaid diagram is showing (click to expand)</b></summary>

- **One issuer, many shops** — every shop gets its own Google Wallet `LoyaltyClass` and every customer gets their own `LoyaltyObject`.
- **No customer app** — the pass lives in Google Wallet; the join page, staff counter and owner console are just web pages.
- **Closed loop** — points/visits/rewards update the same object staff scan at the counter, and owners can send offers back to every saved pass.

</details>

---

## ✨ What’s inside

| Piece | What it does |
|---|---|
| 🏷️ **Pitch page** | `/pitch` — pilot offer, pricing, FAQ, lead form; plan buttons prefill the form. |
| 📥 **Lead inbox** | Platform console PIN `7777` — see enquiries, WhatsApp/call shortcuts, track `new → contacted → pilot → won / lost`. |
| 🏪 **Multi-shop onboarding** | Create a shop from `/` → creates its Wallet class, join page, staff counter and owner console. |
| 📲 **Customer join + short QR** | Unique member code, signed save link and opaque `/save/<slug>/<token>` redirect for printable QRs. |
| 🧑‍🍳 **Staff counter** | Search by code/phone/name, camera QR scan, photo fallback, points, visits, reward redemption. |
| 📊 **Owner console** | Members, join-page views, repeat guests, redemptions, 7-day pulse, recent activity and notifications. |
| ⚙️ **Shop settings editor** | Brand, logo/hero URLs, colour, welcome offer, earn rule, rewards, tiers, links and PINs — synced to Wallet. |
| 📣 **Broadcast offers** | 3 templates, 300-char messages, 3 messages per member per 24h limit, delivery log. |
| 📁 **CSV export** | Excel-safe member export with points, visits, tier, next reward and join date. |
| 🧪 **Demo data** | Two seeded demo shops (Bake Cake, Cake Zone) with demo members and real Wallet classes. |

---

## 🚀 Quick start

```bash
cd rythamo-wallet
./platform/start.sh
```

The script starts the Flask app on `:8010`, opens a public Cloudflare quick tunnel and prints every URL + PIN. Or run locally without a tunnel:

```bash
python3 platform/app.py        # http://127.0.0.1:8010
```

<details>
<summary><b>🔑 Demo URLs & PINs (click to expand)</b></summary>

| Page | Path | Access |
|---|---|---|
| Pitch page | `/pitch` | public |
| Platform console + lead inbox | `/` | platform PIN `7777` |
| Bake Cake join | `/j/bake-cake` | public |
| Cake Zone join | `/j/cake-zone` | public |
| Staff counter | `/s/<slug>/staff` | staff PIN `1234` |
| Owner console + settings | `/s/<slug>/admin` | owner PIN `9999` |

- Seeded members: **Bake Cake** `BAK-0001` Alex · `BAK-0002` Sam Patel · **Cake Zone** `CAK-0001` Riya · `CAK-0002` Meera · `CAK-0003` Kiran Rao.
- On a fresh database, seed demo shops with `python3 platform/seed.py`.
- The current quick-tunnel URL is saved in `platform/out/live_url.txt` and changes when `cloudflared` restarts.

</details>

---

## 🗂️ Project map

```text
platform/
├── app.py                 Flask app: shops, Wallet sync, events, leads, CSV, QR
├── seed.py                Seeds demo shops + demo members (idempotent)
├── start.sh               Starts Flask + public quick tunnel, prints URLs
├── platform.db            SQLite: shops, members, ledger, messages, events, leads
├── templates/
│   ├── index.html         Platform console: shops, onboarding, lead inbox
│   ├── pitch.html         Shop-owner pitch + pricing + pilot lead form
│   ├── join.html          Customer join page + success/save screen
│   ├── staff.html         Staff counter + QR scanner
│   └── admin.html         Owner console, analytics + settings modal
└── static/                Shared CSS, fonts, html5-qrcode

docs/readme/               Visual assets for this README
├── cosmic-strip.svg       Edge-to-edge animated cosmic pixel banner (1600×240)
├── banner-light.svg       Animated theme-aware banner variant (light)
├── banner-dark.svg        Animated theme-aware banner variant (dark)
├── flow.svg               Animated architecture / loop diagram
├── demo-join.gif          Customer join demo
├── demo-staff.gif         Staff counter demo
├── demo-owner.gif         Owner console + settings demo
├── pitch-hero.png         Pitch page hero screenshot
├── make_cosmic.py         Regenerates cosmic-strip.svg (pixel cat + space objects)
└── make_svgs.py           Regenerates banner-light/dark + flow SVGs
```

---

## 🧱 Tech stack & building blocks

- **Backend:** Python 3.15 · Flask · SQLite · `requests` / `google-auth`
- **Wallet:** Google Wallet REST API — `LoyaltyClass` per shop, `LoyaltyObject` per member, save JWTs, `addMessage` notifications
- **Frontend:** Server-rendered Flask templates + vanilla JS · no build step · mobile-first warm/playful design system
- **Images & QRs:** PNG QR generation with `segno` · local static assets · remote shop logos/heroes via HTTPS URLs
- **Hosting (prototype):** Local Flask + temporary Cloudflare quick tunnel
- **Demo capture:** Playwright browser recordings → optimized GIFs via `ffmpeg` palettegen/paletteuse

---

## 🔌 API at a glance

<details>
<summary><b>Open the API quick reference (click to expand)</b></summary>

| Method | Path | Auth | Purpose |
|---|---|---|---|
| `GET` | `/health` | — | Status + issuer ID |
| `GET` | `/pitch` | — | Shop-owner pitch page |
| `POST` | `/api/leads` | public + consent | Create pilot enquiry |
| `GET` | `/api/platform/leads` | `x-platform-pin` | List leads |
| `POST` | `/api/platform/leads/<id>/status` | `x-platform-pin` | Update lead status |
| `GET` | `/api/platform/shops` | — | Public shop list |
| `POST` | `/api/platform/shops` | `x-platform-pin` | Onboard shop + create Wallet class |
| `POST` | `/api/platform/shops/<slug>/sync` | `x-platform-pin` | Ensure Wallet class exists |
| `GET` | `/api/shop/<slug>/public` | — | Join page data |
| `POST` | `/api/shop/<slug>/event` | public | Track `view` / `add_click` |
| `POST` | `/api/join/<slug>` | public | Create member + Wallet object + save link |
| `GET` | `/save/<slug>/<token>` | token | 302 to a fresh Wallet save link |
| `POST` | `/api/shop/<slug>/lookup` | `x-pin` | Search members |
| `POST` | `/api/shop/<slug>/points` | `x-pin` | Add/set points or visits |
| `POST` | `/api/shop/<slug>/redeem` | `x-pin` | Redeem a reward |
| `GET` | `/api/shop/<slug>/admin` | `x-pin` | Stats, 7-day pulse, members, feeds |
| `GET` | `/api/shop/<slug>/settings` | `x-pin` | Read full shop settings |
| `POST` | `/api/shop/<slug>/settings` | `x-pin` | Update shop + sync Wallet class & objects |
| `GET` | `/api/shop/<slug>/members.csv` | `x-pin` | Download member CSV |
| `POST` | `/api/shop/<slug>/notify` | `x-pin` | Broadcast offer |
| `GET` | `/api/qr.png?data=…` | — | PNG QR (max 900 chars) |

</details>

---

## 🗺️ Roadmap

- [x] Multi-shop tenants, per-shop Wallet `LoyaltyClass` + per-member `LoyaltyObject`
- [x] Customer join flow, short opaque save QR links, member CSV export
- [x] Staff counter with camera scanner, photo fallback and manual lookup
- [x] Owner dashboard with 7-day pulse, repeat guests, broadcasts and templates
- [x] Shop settings editor with Wallet class + member-pass sync
- [x] Pitch page, pricing cards, pilot lead form and lead inbox
- [x] Visual README with animated SVGs and live GIF demos
- [ ] Google Wallet publishing approval (in review)
- [ ] Per-staff accounts + audit log · scheduled notifications
- [ ] Stable hosted deployment with a custom domain
- [ ] Apple Wallet pass for iPhone customers

---

## 🎨 README visual toolkit

This file is also a working demo of visuals you can use in a GitHub README. Everything below is rendered above in this document.

<details>
<summary><b>🧩 What’s used here + copy-paste snippets (click to expand)</b></summary>

| Visual | Where it appears above | Notes |
|---|---|---|
| **Edge-to-edge animated SVG** | Top of README | Narrow 1600×240 black pixel strip — falling pixel cat, twinkling stars, crescent moon, ringed planet, spiral galaxy, comets and a UFO. Pure SMIL animation, no scripts. |
| **GIF screen recordings** | “See it in action” | Recorded with Playwright, compressed with `ffmpeg` palettegen/paletteuse. Each is ~2–3 MB. |
| **Shields.io badges** | Under the banner | External SVG badges; use `style=for-the-badge` for the blocky look. |
| **Theme-aware images** | Optional banner variants | `<picture>` with `prefers-color-scheme: dark/light` sources (`banner-light.svg` / `banner-dark.svg`). |
| **Mermaid diagram** | “How the loop works” | Native GitHub rendering from a ` ```mermaid ` block. |
| **Animated flow SVG** | “How the loop works” | `flow.svg` — dashed connectors + moving dots via SMIL; static fallback stays readable. |
| **GitHub alerts** | Near the top | `> [!NOTE]`, `> [!TIP]`, `> [!WARNING]` blockquote callouts. |
| **Collapsible sections** | Several sections | `<details><summary>…</summary>` keeps long content tidy. |
| **HTML table grid** | Two GIFs side-by-side | `<table><tr><td width="50%">` for side-by-side media with captions. |
| **Captions & keys** | GIF captions and top links | `<sub>` for small captions and `<kbd>` for key-style chips. |
| **Task list** | Roadmap | `- [x]` / `- [ ]` checkboxes. |
| **Code blocks** | Quick start & project map | Fenced code blocks with language hints. |

### 1) Edge-to-edge animated SVG strip

```html
<p align="center">
  <img src="docs/readme/cosmic-strip.svg"
       alt="Pixel-art cosmic banner with a falling cat and stars"
       width="100%">
</p>
```

The top banner is a **1600×240** narrow pixel-art strip scaled to 100% width. The cat is traced from the reference pixel art, then animated falling across the starfield while the stars twinkle, the moon and planet bob, the galaxy rotates, comets shoot by and a tiny UFO hovers. All motion is SMIL (`<animate>`, `<animateTransform>`, `<animateMotion>`), so it animates inside an `<img>` with no scripts. Regenerate it with:

```bash
python3 docs/readme/make_cosmic.py
```

### 1b) Theme-aware animated SVG banner (optional variant)

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
            srcset="docs/readme/banner-dark.svg">
    <source media="(prefers-color-scheme: light)"
            srcset="docs/readme/banner-light.svg">
    <img src="docs/readme/banner-light.svg" alt="Rythamo Shops" width="100%">
  </picture>
</p>
```

Animations live inside the SVG as SMIL (`<animate>`, `<animateTransform>`, `<animateMotion>`), so they work when the SVG is loaded as an image — no scripts needed. Regenerate both theme-aware banners + the flow diagram with:

```bash
python3 docs/readme/make_svgs.py
```

### 2) Embedding a GIF

```html
<p align="center">
  <img src="docs/readme/demo-owner.gif" alt="Owner console demo" width="100%">
</p>
```

Or in plain Markdown:

```md
![Owner console demo](docs/readme/demo-owner.gif)
```

GIF tips for GitHub: keep each file around 2–5 MB, 8–12 fps, 500–1000 px wide, and loop short flows (8–15s). Convert a screen recording with ffmpeg:

```bash
ffmpeg -i recording.webm \
  -vf "fps=10,scale=900:-1:flags=lanczos,\
split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];\
[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" \
  -loop 0 out.gif
```

### 3) Badges, alerts & collapsible sections

```md
![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge)

> [!WARNING]
> Only test-account Google accounts can save passes until publishing
> approval lands.

<details>
<summary><b>Open the hidden section</b></summary>

Hidden markdown goes here.

</details>
```

### 4) Mermaid diagrams

Mermaid is rendered natively by GitHub from a fenced `mermaid` block (the large diagram above uses this). A minimal example:

```mermaid
flowchart LR
  A[Counter QR] --> B[Join page] --> C[Wallet pass] --> D[Staff adds points]
```

> [!TIP]
> Assets are plain files in `docs/readme/` and use relative paths, so they render in a local Markdown preview and on GitHub once pushed — no external image host required (except the optional shields.io badges).

</details>

---

## ⚠️ Honest limits (prototype)

- **Publishing approval is pending** — public Google Wallet saves and real-device notifications unlock after Google approves Rythamo Studio's issuer.
- **Quick tunnel URLs are temporary** — run `./platform/start.sh` on the demo machine; for real pilots use a stable HTTPS host and rotate the default demo PINs (`1234` / `9999` / `7777`).
- **No per-staff accounts yet** — one staff PIN and one owner PIN per shop; ledger actions are attributed to `staff`.
- **Settings sync is synchronous** — it patches the class and all member objects in parallel (up to 8 workers); move to a background job for hundreds of members.
- **Static member QR** — the pass QR encodes the member code; staff should glance at the member name on screen for high-value redemptions.

---

## 🙌 Contact

<p align="center">
  <b>Rythamo Studio</b> · AI Systems · Code · Motion<br>
  <a href="https://rythamo.qzz.io">Portfolio</a> ·
  <a href="mailto:vishnuvardhanthe8055@gmail.com">Email</a> ·
  <a href="tel:+919985508027">+91 99855 08027</a>
</p>

<p align="center">
  <sub>Built with Flask, SQLite, Google Wallet Loyalty API and a lot of emoji. 🍰</sub>
</p>
