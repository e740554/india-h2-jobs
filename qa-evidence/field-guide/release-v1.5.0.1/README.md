# Atlas v1.5.0.1 visibility check

Date: 2026-09-26. These checks describe the local production build, not deployment status.

## Changed behavior

Occupation tooltips now sit outside the clipped map pane. They display the full title and current value on pointer hover and keyboard focus. Viewport placement keeps them readable near the edge. Pointer travel into the tooltip preserves it. Escape dismisses it without moving focus. Selection, a mode change, resize, and report preview clear it.

At 320 CSS pixels, the mode controls wrap inside three equal columns. Long tooltips use the usable viewport width, which excludes the scrollbar.

## Browser evidence

Tested the actual built page in Chromium through the in-app browser at the normal desktop viewport and a 320 x 640 viewport.

| Check | Result |
| --- | --- |
| Fire Protection Systems Design Engineer | Full title and `H2 Adjacency: 5.5 / 10` visible beyond the map pane, inside the viewport |
| Native pointer hover | Opens the title and score; moving onto the tooltip keeps it visible |
| Pointer path through cell gutter | DOM hit testing reaches the tooltip 3 pixels beyond the cell, before the neighboring cell; final tooltip gap is 2 pixels |
| Keyboard arrows, Home, End | Full tooltip follows the focused occupation |
| Escape | Hides the tooltip, removes its description link, and retains occupation focus |
| Enter selection | Opens role details, keeps the selected map cell marked, and hides the tooltip |
| List alternative | Full Fire Protection title and `5.5 /10` remain visible and selected |
| Longest visible title at 320 pixels | All title lines and score fit; tooltip spans x=12 to x=293 within a 305-pixel usable viewport |
| Horizontal reflow | Document scroll width equals usable viewport width: 305 pixels |
| Model Demand | Tooltip uses modeled workers and lifecycle phase; no stale score label |
| Mode change and report preview | Old tooltip is hidden; the branded briefing opens with dataset v1.5.0.1 |
| Console | No warning or error entries during the checked journey |

![Full occupation tooltip at the right side of the map](desktop-tooltip.png)

![Long occupation title in a 320-pixel viewport](narrow-tooltip.png)

## Automated verification

- Full suite: 267 tests passed, including eleven new tooltip placement and pointer-path cases.
- Production build: `python build/build.py --base-url /workforce-atlas` completed.
- Both generated JavaScript files passed `node --check`.
- Dataset diffs change only `dataset_version` from `1.5.0.0` to `1.5.0.1`. Occupation records, scores, and model inputs remain unchanged.

## Limits

Claude Opus 5.5 reviewed the change through the Claude Code subscription. It found no P0/P1 issues and one P2 pointer-path issue. The initial 8-pixel tooltip gap crossed the map's 4-pixel cell gutter. The final 2-pixel gap intercepts the pointer before a neighboring cell. Four additional regression cases cover right, left, above, and below placement.

This is targeted browser verification, not an accessibility certification. Screen-reader announcement timing and physical touch hardware were not tested. The report preview was checked; PDFs were not rendered again because report layout and print rules did not change. The existing print rule hides the body-level tooltip. Prior report pagination evidence remains under `../release-v1.5.0.0/`.

The launch video is not created by this release. Its implementation brief is `plans/atlas-launch-video-handoff.md`. Website integration under the HyGOAT domain remains separate work.
