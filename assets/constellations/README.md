# Constellation artwork

`points.json` holds every team star field. Each star is `[x, y, radius]`; snake and
stallion also retain a fourth opacity value. Coordinates use a 900 by 560 viewBox.
`contours.json` contains outlines used for fine detail stars. React components
render these samples at build time; sampling does not run in the browser.

The pig, ox, goat, and tiger PNGs came from the original design reference at
`https://zodiac-website-iota.vercel.app/marks/{pig,ox,goat,tiger}.png`.
Monkey, snake, and stallion use the existing `assets/uploads/zodiac-banner.png`;
dragon uses `dragon.png`; the flagship uses the uploaded Zodiac logo.
Keep these sources for reproducible artwork generation, including unassigned animals.

## Regeneration

Run from the repository root with Python, Playwright, and Microsoft Edge available:

```text
python scripts/sample_team_constellations.py monkey
python scripts/sample_team_constellations.py dragon
python scripts/sample_team_constellations.py snake stallion
```

With no shape arguments, the command regenerates all four supported team shapes.
Snake and stallion preserve the original banner silhouettes with deterministic,
varied-size stars and a 4.5-unit minimum spacing for added samples. The homepage
continues to use the original banner samples independently of team-page density.
The dragon's 360-unit outline is shared by its homepage and team-page renderers.

Other maintained commands:

- `python scripts/sample_banner_constellation.py` writes `banner-stars.json` for commerce.
- `python scripts/sample_banner_constellation.py --dense` writes `banner-stars-dense.json`
  for the larger homepage atlas. Both datasets are used and intentionally distinct.
- `python scripts/trace_constellations.py` traces the original local marks into contours.
- `python scripts/export_constellation_marks.py` exports missing monkey, dragon, and
  Zodiac source PNGs from contours. It skips existing PNGs.

These commands write constellation data or marks only; they read uploaded assets without
modifying them. Run `npm run build` after regeneration to update the static export.
