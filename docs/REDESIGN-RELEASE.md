# A10 release checklist — awaiting explicit owner approval

Working branch: feature/studio-redesign. Tested code SHA: eb6aa11a8fedece4516ff807bea0b519a43a2acb. Successful CI: https://github.com/iakimlabs/iakimlabs.github.io/actions/runs/49079353119. Baseline main: 423e1a679c0a6f2f8efcc130a3e8f7b0f0cd2273. Documentation-only follow-up does not change generated site files. No deployment, main merge, live-site verification or release claim yet.

## Required before merge

- Owner visually accepts desktop/mobile layout, light/dark and chosen brand palette; review axe incomplete contrast areas, zoom and actual translation behavior, and screen-reader experience. Firefox/WebKit not executed; verify if available.
- Confirm IFS existing screenshot data is demonstration-only and permitted for publication. Old image paths remain available but are not newly rendered in redesigned case study.
- Confirm approved FlutterNoise public title (private source currently uses Sonuvio), and Mouse Crumbs closed-test status/version against Play Console. New product labels are descriptive statuses, not store-release claims.
- Explicit owner authorization to merge feature/studio-redesign into main. Earlier instruction forbids changing main without approval.

## After separate authorization only

Confirm main and branch heads, ensure final CI green, merge approved changes, push main, inspect GitHub Pages workflow status and any check annotations, verify live homepage and canonical route list, existing Mouse Crumbs privacy URL, robots/sitemap, palette and contact/test links. Record deployed SHA and CI URL; do not claim success until deployment and HTTP checks pass. No extra tasks beyond A10.

Status: BLOCKED by manual release acceptance and separate main-merge authorization.
