# A04 — Information architecture and publication scope

Status: DESIGN CHECKS PASS / OWNER PUBLICATION-SCOPE DECISION REQUIRED. No public templates changed.

Baseline: 93a4671f2746b869794af28d263104fa8d357cb2. Web skills pinned at fe49099dcec5ad42cc5ef19ff6206d7bde3ac46e. Applied web-architect, jekyll-development, web-ux, web-seo and web-quality-gate. Existing tree, configuration, site guide, store buttons, status includes and legal routes reviewed. A03 is approved.

## Decisions

- Keep Jekyll, GitHub Pages and Bootstrap; no framework migration or server-side dependency.
- Navigation: Apps, Games, Engineering, Labs, Studio, Journal, Contact. Logo links home. Studio uses existing /about/ URL rather than adding a duplicate.
- Preserve both existing collection permalink patterns: /apps/:name/ and /web/:name/. Product classification does not determine the canonical detail URL. The Games landing links to existing game detail routes. Engineering links to existing web case studies.
- /apps/ becomes the Apps landing; keep the existing all-product catalog behavior on /products/ and provide conspicuous links to all apps and games from /apps/. Retain /web/ as a case-study index. No redirects needed for existing routes.
- Keep domain, email, contact subject parameters, product packages, store status behavior and legal contents. Do not silently revise app privacy claims.
- No fabricated releases, client metrics or team size. No unapproved project names or assets in public source, generated HTML, feeds or sitemap. A feature branch on a public repository is not a privacy boundary.

## Route contract

| Existing path | Source | Target canonical path | Role |
|---|---|---|---|
| / | index.html | / | Studio landing, four directions, selected approved products |
| /apps/ | apps/index.html | /apps/ | Apps direction; explicit Games and full catalog links |
| /apps/mousecrumbs/ | _apps/mousecrumbs.md | /apps/mousecrumbs/ | Existing canonical game detail; never move to /games/mousecrumbs/ |
| /apps/mousecrumbs/privacy/ | apps/mousecrumbs/privacy.md | /apps/mousecrumbs/privacy/ | Exact store-linked privacy URL; keep contents and package |
| /web/ | web/index.html | /web/ | Existing engineering case-study index |
| /web/ifs/ | _projects/ifs.md | /web/ifs/ | Existing case canonical URL; privacy and claims review |
| /about/ | about.html | /about/ | Studio navigation label; keep canonical URL |
| /contact/ | contact.html | /contact/ | Support, testing, collaboration; preserve subject query |
| /privacy/ | privacy.md | /privacy/ | Legal hub; preserve app and website policies |
| /404.html | 404.html | /404.html | Custom not-found page |
| /robots.txt | robots.txt | /robots.txt | Existing crawler rules and sitemap pointer |
| /sitemap.xml | jekyll-sitemap plugin | /sitemap.xml | Generated sitemap; verify build |
| — | new products/index.html | /products/ | Full catalog, existing filters/search |
| — | new games/index.html | /games/ | Games direction; links to canonical /apps/:name/ |
| — | new engineering/index.html | /engineering/ | Engineering capabilities; link to /web/ cases |
| — | new labs/index.html | /labs/ | Lab philosophy; approved experiments only |
| — | new journal/index.html | /journal/ | Studio updates, truthful empty state |
| — | future _posts/ | /journal/:year/:month/:day/:title/ | Published entries only; explicit permalink |

All 12 existing route contracts retained in this proposed matrix; 18 distinct route patterns. /sitemap.xml is generated, not checked in. Preserve CNAME, assets paths and query links (e.g. /contact/?subject=Tester%20for%20Mouse%20Crumbs). Build and actual HTTP/canonical verification are implementation and release gates, not claimed here.

## Data model

Existing _apps and _projects are authoritative records. No duplicate product records and no change to existing slugs or collections. Additive optional fields only; legacy entries must continue rendering.

| Source | Fields / behavior |
|---|---|
| _data/studio.yml | Approved studio descriptor, slogan, introduction, principles, founder and contact; contact email remains site.email |
| _data/directions.yml (new) | id, title, summary, url, icon, order; exactly apps/games/engineering/labs; no customer or unpublished project data |
| _apps/*.md | existing title, tagline, type (app/game), order, featured, icon, platforms, status and per-platform statuses, screenshots, privacy, package and store URLs; optional cover and studio_stage |
| _projects/*.md | existing title, summary, cover, featured, order, type, tags, screens, stats; optional studio_stage; review screenshots and metrics before new exposure |
| _data/labs.yml (new, optional) | only approved public entries: id, title, summary, stage, optional verified link and image; no placeholder entries |
| _posts/*.md (future) | approved title, date, description, category, optional image; categories Studio News, Releases, Development, Engineering; no fictitious posts |

Studio stage is an editorial status (released, beta, in-development, research), not a substitute for platform-specific distribution status. Keep existing status keys live, closed-testing, testflight, in-development, coming-soon and existing fallbacks. Display accurate platform-specific status; store CTAs require verified target URL and corresponding status. A generic studio stage cannot enable a download. Do not infer IFS commercial availability from an existing case page.

Publication is opt-in at content review, not a hidden flag: do not place unpublished/confidential material in the website repository. Only approved public records enter output collections. An empty Apps or Labs direction presents the studio's capability/approach and a factual empty state, never a fake product. A Journal with no approved entries presents a concise truthful empty state.

## Visitor flows and acceptance

| Audience | Flow | Acceptance |
|---|---|---|
| New visitor | Home → direction → product or capability | Studio scope understood before product listing |
| Game player | Games → canonical game page → store or test CTA | Closed testing not portrayed as release |
| Tester | Game → Become a tester → Contact | Subject prefilled; email app opens only after user submits |
| App user | Apps or Products → detail → Support / Privacy | Existing URLs and email preserved |
| Organisation | Engineering → /web/ case → Contact | No unverified claims or confidential screenshots |
| Curious visitor | Labs / Journal → approved update | No private work or fake entries |
| Returning visitor | Old bookmarked URL → same content | No broken routes or duplicate canonical pages |

Mobile menu, keyboard/focus, light/dark, long translated labels, empty states and reduced motion require actual browser testing during A05–A09.

## Publication scope gate

Recommended initial scope: only content already public in the baseline (Mouse Crumbs and IFS), subject to factual/status verification and IFS screenshot/metrics privacy review. No additional product announcements until separately authorised. Apps and Labs may describe the direction without names; Journal stays empty until an approved entry exists. Alternatively, owner may provide an explicit list of additional projects approved for public announcement and their release/development status. The existing public IFS case is not evidence of permission to expose new internal data.

## Validation

- PASS: source inventory, existing routes and collection compatibility; all 12 existing URL patterns preserved; target route patterns are unique.
- PASS: additive model retains legacy status fields, app privacy linkage, package and contact contracts.
- PASS: approved A03 direction names and brand carried into IA.
- OWNER DECISION REQUIRED: approve initial publication scope (existing public items only) or explicitly name additional projects. No names of unpublished projects written to this repository.
- NOT RUN: Jekyll build and rendered navigation/HTTP/SEO checks, because this stage is documentation-only; required in implementation gates.
- A05 starts after owner confirms publication scope. Production main untouched.
