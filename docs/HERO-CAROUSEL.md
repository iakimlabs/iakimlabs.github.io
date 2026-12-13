# Homepage direction carousel

Approved follow-up to the published redesign. Replaces the misleading static 01/04 label with four genuine, original vector compositions (Apps, Games, Engineering, Labs). Each slide links to its existing direction page and uses the selected palette's CSS variables. Existing orbit reused for Labs. No new assets or libraries.

Default rotation every six seconds; previous/next, four indicators, touch swipe, arrow keys, pause/play. Manual interaction stops rotation until explicitly restarted; hover and hidden tab pause the timer. Reduced-motion preference disables automatic start. No JavaScript: Apps remains visible with its link; no fake count or inactive controls.

Gate: existing full quality workflow plus carousel timer/touch/no-script tests and navigation tests in all 24 palette/theme/viewport configurations. Feature branch only, not yet deployed. Full Jekyll build in CI because local dependency installation is unavailable.

CI 49081887482 passed build, JS syntax, 336 contrast checks and 686 internal references; carousel initialization failed because five list selectors were accidentally reduced to single-element selectors during patch generation. Restored list selectors and added immediate JS runtime-error assertions. Full gate pending.

## Fade update
Owner requested removal of arrows, dots and the visible control bar. The four slides now cross-fade in 450ms with stable dimensions; the desktop art is a transparent next-slide button, mobile supports horizontal swipe only. Rotation remains enabled by default every six seconds and restarts its countdown after manual change; pauses on hover, keyboard focus, hidden tab or active gesture. Reduced motion disables autoplay and transitions by default. An accessible pause/play button is only visible when keyboard-focused, rather than a permanent control. Existing caption links and counter remain. No-script fallback is static Apps with no counter. Full quality CI required before publication.
