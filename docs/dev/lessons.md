# Product lessons

## 2026-09-25: Report pagination

Keep each downloaded report heading with its introduction and opening content.
Repeat table headers, keep rows intact, and keep short sections together.
Inspect rendered pages in Atlas, scenario, and gap reports before release.
CSS declarations alone do not prove that pagination works.

## 2026-09-26: Check the browser print engine

Verify reports with the print engine used by the product. A reference renderer can miss browser-specific footer behavior.
Inspect page images as well as extracted PDF text, and refresh those images after every PDF change.
Use a static font instance when variable-font PDF output loses the font name needed for verification.

## 2026-09-26: Map tooltip visibility

Keep floating occupation details outside the map's clipped container and within the viewport.
Check the right edge, bottom edge, long titles, keyboard focus, Escape dismissal, and pointer travel into the tooltip.
A readable first cell does not prove that every occupation's score is accessible.
At 320 CSS pixels, measure the usable viewport width after scrollbars. Let mode labels wrap instead of widening the page.
