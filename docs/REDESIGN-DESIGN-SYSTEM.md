# A05 — Design system

Approved A03 palette and A04 scope. Existing templates and route contracts retained. Main stylesheet now defines studio tokens and theme-aware text/link/status roles; introduces responsive studio-display, studio-kicker, studio-grid and studio-panel primitives for A06. Focus states, touch sizes, wrapping, reduced motion and theme switch state are improved. Existing product icons and colour identity remain. Raster logo/social image updates belong to A06; current SVG favicon and header geometry retained and recoloured. No new fonts, CDN dependencies or external assets. No changes to legal texts or product claims.

## Required checks

- Jekyll production build in feature-only validation workflow; no deployment.
- Existing route and privacy checks; test source file exclusion.
- Chromium smoke at 320, 390 and 1440 CSS px in both themes; keyboard focus, mobile navigation, theme persistence, reduced motion, selected token contrast and screenshot generation. No artifact uploads; logs only.
- Review actual visual appearance before final approval; automated smoke is not full WCAG compliance. Broader accessibility, translations, cross-browser and performance remain A09.

Status: implementation prepared; mandatory verification pending. Do not start A06 before A05 gate passes.
