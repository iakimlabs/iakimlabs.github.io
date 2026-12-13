# Homepage direction carousel

Approved follow-up to the published redesign. Replaces the misleading static 01/04 label with four genuine, original vector compositions (Apps, Games, Engineering, Labs). Each slide links to its existing direction page and uses the selected palette's CSS variables. Existing orbit reused for Labs. No new assets or libraries.

Default rotation every six seconds; previous/next, four indicators, touch swipe, arrow keys, pause/play. Manual interaction stops rotation until explicitly restarted; hover and hidden tab pause the timer. Reduced-motion preference disables automatic start. No JavaScript: Apps remains visible with its link; no fake count or inactive controls.

Gate: existing full quality workflow plus carousel timer/touch/no-script tests and navigation tests in all 24 palette/theme/viewport configurations. Feature branch only, not yet deployed. Full Jekyll build in CI because local dependency installation is unavailable.
