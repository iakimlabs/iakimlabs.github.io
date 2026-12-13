# A07 — Public directions and products

Owner approved the exact ten projects recorded in A04. Public English copy based on current repository README and product documentation; no private repository URLs, APK links, operational configuration, customer information or unpublished assets added. Statuses describe development, not store availability.

| Project | Direction | Published editorial status / evidence |
|---|---|---|
| Mouse Crumbs | Games | Existing Google Play closed testing; store preparation notes document console test version 1.3.2. Prepared 1.4.1 is not advertised as a store release. No store-console login or external availability check. Existing policy file untouched. |
| SelfTape | Apps | In development; rehearsal, speech cues and recording from main README. |
| SysUtils | Apps | Private beta; README confirms private FTP client beta, not store release. |
| FlutterNoise | Apps | In development; ambient sound mixer and rain project from current source README. Owner-approved public project label retained despite differing source display name; verify branding before production publication. |
| CatchRoute | Apps | In development; current PRD describes map points, areas, route and tracking intent, no public release. |
| MarbleShift | Games | In development; README describes tilt-controlled mechanical maze and Android prototype. |
| IFS | Engineering | Case study; current README confirms document repository and integrations; no commercial availability claim. |
| ArtemisIngest | Engineering | In development; feature branch README explicitly says not production-ready. |
| Timmy Tested | Labs | Pre-production; README confirms concept, launch pending. |
| iakimlabs-skills | Labs | In development; private library README, no public installation link or license claim. |

New collections entries use studio-product layout when pre-release. No invented app icon, privacy text or store link. Footer and privacy index include only existing policy pages. IFS canonical URL preserved; existing screenshots and unverified metrics are no longer rendered. Original assets remain at their existing public URLs; actual visual/privacy inspection is still required before A10 (do not assume that exclusion from rendered pages makes existing assets private). No private or additional projects added.

Full catalog /products/ uses authoritative collections and Labs data, retains text search, category/testing/target-platform filters and truthful counts. Apps/Games/Engineering/Labs landing pages, legacy /web/ case list, existing URLs and contact subject retained. Journal link appears once page exists in A08. No changes to other repositories.

Source checks: exact ten names, unique slugs, allowed stage values, existing legal source unchanged apart from index links, no private repo URLs in new public records. Mandatory build and Chrome regression in CI. Local full Jekyll unavailable in sandbox, as recorded in A06. Status: PASS at 3f2dad9; see final gate.

First CI 49078461745: build, contrast, routes, first mobile reflow and category/status counts passed. Search interaction was blocked by a test-only ambiguous locator (input and cards shared data-search). Use accessible searchbox name; retain search assertions and repeat full gate.

Final gate: CI 49078556426 succeeded at 3f2dad9aa73530ac63f0b1134751cdca5c0d1d97. All four palette builds and 24 responsive browser configurations passed, including ten-card catalog, category/testing filters, search, empty-state and existing routes/privacy. Local Node predicate fixture verified eight filters; full local Jekyll unavailable. Final human visual/privacy review still required before publication.
