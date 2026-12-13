# A05 — Design system

Approved A03 palette and A04 scope. Existing templates and route contracts retained. Main stylesheet now defines studio tokens and theme-aware text/link/status roles; introduces responsive studio-display, studio-kicker, studio-grid and studio-panel primitives for A06. Focus states, touch sizes, wrapping, reduced motion and theme switch state are improved. Existing product icons and colour identity remain. Raster logo/social image updates belong to A06; current SVG favicon and header geometry retained and recoloured. No new fonts, CDN dependencies or external assets. No changes to legal texts or product claims.

## Required checks

- Jekyll production build in feature-only validation workflow; no deployment.
- Existing route and privacy checks; test source file exclusion.
- Chromium smoke at 320, 390 and 1440 CSS px in both themes; keyboard focus, mobile navigation, theme persistence, reduced motion, selected token contrast and screenshot generation. No artifact uploads; logs only.
- Review actual visual appearance before final approval; automated smoke is not full WCAG compliance. Broader accessibility, translations, cross-browser and performance remain A09.

Status: PASS — A05 automated gate completed at 2cc9ad3. Full manual visual and accessibility review remains A09/A10.

## Configurable palettes (owner-approved A05 extension)

Edit only `active_palette` in `_data/theme.yml`, then commit and build. Available: `graphite_orange` (default), `graphite_blue`, `graphite_green`, `legacy_green` (original green/violet/cyan and dark/light backgrounds; adjusted text accent and contrast roles for accessibility). Each palette defines its light/dark color roles, buttons, status, focus, link RGB, logo and browser theme color. Product accents are separate. Jekyll generates theme.css and SVG favicon from the chosen palette; existing raster logo/social images are still unchanged until A06. Theme preference is independent of studio palette. CI validates all palettes, builds each one and checks browser behavior; no screenshots uploaded. Original A05 CI passed build and JS syntax, but failed browser installation; use runner Chrome or Chromium, otherwise install Playwright Chromium. No claim of successful browser checks until CI completes.

### Reflow correction
CI at bba9bdc passed Jekyll, JS syntax, all 336 contrast pairs and Chrome startup. Browser failed at 320px homepage horizontal reflow. Corrected oversized Bootstrap row gutters relative to container padding, header sizing and narrow flex/text wrapping. Added overflow diagnostic (viewport and offending elements), retaining the same assertion. Browser revalidation required.

CI at 97538d7 passed initial 320px homepage reflow, focus and menu checks; stopped on theme switching. Root cause: a single-element selector was mistakenly used before `.forEach`, aborting main.js. Restored the multi-element selector; added early uncaught JS error assertion. Final gate passed; see evidence below.

### Final gate
CI https://github.com/iakimlabs/iakimlabs.github.io/actions/runs/49075082941 (commit 2cc9ad3ca40ba688eee1dc1b2e0d200ea7c1987d): success. Production Jekyll build, JS syntax, all four palette builds, 336 contrast pairs and all 24 browser configurations passed. Each configuration tested navigation, keyboard focus, persistent theme, existing routes, reflow and screenshot generation. Screenshots were temporary and not visually inspected. No production changes.
