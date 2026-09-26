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
