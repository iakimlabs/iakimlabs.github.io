# A03 — Brand identity proposal

Status: APPROVED by owner. Design specification only; not a production change.

Baseline: 423e1a679c0a6f2f8efcc130a3e8f7b0f0cd2273. Skills: web-studio at fe49099dcec5ad42cc5ef19ff6206d7bde3ac46e; brand-identity, web-design, web-accessibility, web-quality-gate. The skill library PR #2 passed CI; its main has not been changed by this task.

## Positioning

Working concept: Independent Digital Lab. Public descriptor: Independent digital studio. Keep the existing lowercase name and domain. Primary line: **Ideas into reality.** Supporting line: **We build thoughtful software, playful experiences and reliable digital systems.**

Audiences: people looking for useful apps and games; testers and users seeking support; organisations seeking engineering capabilities; people interested in experiments. Lead with the studio, not its founder or a store catalog. Founder information belongs on Studio; no invented team, client names, ratings or metrics. Existing public Mouse Crumbs and IFS are the initial product proof points, subject to factual and privacy review before publication. Do not announce other projects without owner approval.

Four proposed directions: Apps (everyday tools), Games (playful experiences), Engineering (reliable digital systems), Labs (experiments and prototypes). The full routing/data model belongs to A04, not A03. No empty or fabricated product listings.

## Visual identity

Creative Technology Studio: editorial hierarchy, warm paper/graphite contrast, energy orange, restrained lavender for Labs. Avoid a phone-only hero, Android-specific brand palette, generic card walls, excessive gradients, stock team imagery and device mockups unrelated to real products. Use a lightweight geometric orbital motif representing experimentation, with static fallback and reduced-motion support. Use actual product screenshots where authorised; concepts must not be presented as product evidence.

### Logo

Option A (recommended): preserve the geometry of _includes/logo.html and the lowercase wordmark; change the brand fill to energy orange and use graphite interior in both themes. The mark must remain legible at favicon scale. Recolour favicon and approved raster/social assets together in A05/A06 after approval; no changes to app icons. Option B: retain existing mark and green identity (less differentiation from Android). Do not introduce an unrelated new logo or redesign store icons as part of this stage. Current source geometry is documented in _includes/logo.html and assets/img/favicon.svg; binary asset visual review remains pending.

### Proposed palette

| Role | Dark | Light |
|---|---|---|
| Canvas | #101114 | #F2F1EC |
| Surface | #1B1D23 | #FFFFFF |
| Main text | #F2F1EC | #101114 |
| Muted text | #A4A8B3 | #555B66 |
| Accent text and links | #FF7139 | #A43A16 |
| Primary button fill | #FF7139 | #FF7139 |
| Primary button text | #101114 | #101114 |
| Labs accent text | #B6A5FF | #5943A0 |

Never use energy orange as normal text on light canvas. Statuses need text, not colour alone. Focus/borders/hover/disabled states to be verified against actual components in A05.

### Calculated contrast (WCAG sRGB relative luminance; normal text minimum 4.5:1)

| Pair | Foreground | Background | Ratio |
|---|---|---|---|
| Dark text | #F2F1EC | #101114 | 16.69:1 |
| Dark muted | #A4A8B3 | #101114 | 7.94:1 |
| Dark accent | #FF7139 | #101114 | 6.90:1 |
| Dark button text | #101114 | #FF7139 | 6.90:1 |
| Light text | #101114 | #F2F1EC | 16.69:1 |
| Light muted | #555B66 | #F2F1EC | 6.04:1 |
| Light accent | #A43A16 | #F2F1EC | 5.81:1 |
| Light button text | #101114 | #FF7139 | 6.90:1 |
| Dark Labs accent | #B6A5FF | #101114 | 8.82:1 |
| Light Labs accent | #5943A0 | #F2F1EC | 6.79:1 |
| Dark surface accent | #FF7139 | #1B1D23 | 6.16:1 |
| Light surface accent | #A43A16 | #FFFFFF | 6.57:1 |

All listed pairs pass the proposed normal-text threshold. This is not a rendered accessibility audit or a WCAG conformance claim. Interactive states, zoom, keyboard, touch targets and actual rendering remain for A05/A09.

### Typography and imagery

Retain Space Grotesk (display), Inter (body), JetBrains Mono (technical labels); system fallbacks. Use fluid sizes and generous spacing, limited label letter spacing, readable paragraphs. Existing Google Fonts CDN use is documented; license/provenance and self-hosting decision before asset redistribution. No third-party reference imagery is copied. Inventory existing logo, favicon, social OG, app icons and IFS imagery; verify ownership and remove/redact customer data before any new exposure.

## Editorial concept

Hero: studio statement, supporting line, primary CTA Explore our world, secondary CTA Meet the studio, original geometric motif. Then four directions, selected real products, approved in-development updates, studio principles, recent Journal entries only when available, contact. Use different editorial compositions for each section; avoid placeholder releases or fabricated news. Keep both themes. Mobile starts with message and actions rather than oversized decorative art.

Public example:

> Independent by design. Curious by nature.
>
> iakimlabs is an independent digital studio exploring software engineering, game development and creative technology. We believe useful software should feel intuitive, games should spark curiosity, and complex systems should make life simpler.

## References (structure, not copied assets)

- https://panic.com/ — separate software, games, hardware under one brand.
- https://ustwo.com/ — positioning, capabilities, insights and contact.
- https://www.supergiantgames.com/ — independent studio, products and news.

## Gate and decisions

- PASS: baseline and existing logo source inspected; four relevant skill instructions read; public reference site text checked; proposed text contrast pairs calculated.
- BLOCKED: published iakimlabs.com not retrievable through available web tool; actual desktop/mobile appearance and binary logo inspection not verified.
- NOT RUN: rendered browser/keyboard and build tests (no production templates or CSS changed in A03); deferred to implementation gates.
- APPROVED: owner explicitly accepted all A03 decisions: Independent Digital Lab, Ideas into reality, graphite/orange palette, retained logo geometry with recolouring, and Apps/Games/Engineering/Labs. Approval does not extend to unannounced projects or production publication.
- A04 may begin; preserve routes, app privacy URLs, domain and email. No production merge before A10 approval.
