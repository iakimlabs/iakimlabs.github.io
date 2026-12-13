# A09 quality gate

Automated gate: production Jekyll build, Node syntax, site_quality.py (all rendered HTML routes, canonical, metadata, sitemap, local links and anchors, images and JSON-LD), quality_browser.py (axe WCAG tags, both themes on 320/1440px, no-script contact safeguard, Lighthouse mobile/desktop lab targets LCP <= 2500ms and CLS <= 0.1), four palette builds with 24 browser configurations. Tools installed only on runner; no report uploads, no deployment. External availability, field INP, screen reader testing, real translations and visual inspection remain separate manual checks. Legacy IFS images are not rendered; old public paths are retained, owner must verify that they contain only authorised demo data. FlutterNoise is the approved label; current private source uses Sonuvio. No other projects approved. Main untouched.

Local full build unavailable: missing Jekyll gems and GitHub DNS. Local static/fixture checks and actual CI build are distinguished. Results pending.
