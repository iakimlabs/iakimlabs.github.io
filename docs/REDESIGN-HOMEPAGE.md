# A06 — Studio homepage

Approved A03 positioning and palette; A04 directions and scope. Replaced phone mockup with an original CSS-variable-driven geometric SVG. Editorial layout, four data-driven directions, existing featured products, Labs, principles and contact. Journal appears only when a real post exists. New direction routes become linked when A07 creates them; until then existing routes or section anchors are used. No fabricated news or release claims; IFS featured illustration is abstract rather than a new customer screenshot. Existing product data and privacy untouched.

Brand raster variants: palette-specific 512x512 PNG mark and 600x315 PNG social card, using the existing mark geometry and original typographic composition. The old stable asset paths are retained as default orange variants. Head resolves palette-specific Apple icon and default SEO markup; product-specific images are not overridden. New palette definitions require corresponding raster variants. Default remains graphite_orange.

Static preparation checks: four direction IDs, target/fallback inventory, unique heading IDs, PNG chunk integrity and palette verification. Local full Jekyll build unavailable in current sandbox (network DNS and gems); mandatory production build and Chromium tests use existing CI. CI extended to assert new homepage structure, existing internal destinations and active raster metadata. No main change. No artifact uploads. Status: pending CI.

CI 49077991976: build, JS and contrast passed; homepage lacked expected active OG path. Declare the homepage image explicitly and provide fallback social-image tags only when SEO markup does not emit them. Keep product-specific metadata. Repeat full gate.

Final gate: CI 49078059525 (e0f4f5b) passed build, palette validation and responsive Chromium smoke for all four palettes, including current home links and active brand metadata. No main change. Manual visual review remains A09/A10.
