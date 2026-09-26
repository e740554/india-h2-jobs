# v1.5.0.0 release evidence

Date: 2026-09-26. Checkout verdict: SHIP. Release authorization: the founder requested all fixes, a version update, commit, and push. This record describes local acceptance. GitHub workflow results and live deployment must be checked after push.

## Accepted changes

- Map selection persists through redraws. SVG controls use a labeled button group, one tab stop, and visible keyboard focus.
- Scenario suggestions and worker labels identify modeled demand.
- Methodology identifies Claude-generated judgment scores and explains that prompts or model changes can change rerun results.
- Reports record scope definitions and counts, and identify customized targets separately from presets.
- Supply, demand, and net totals use the same covered population. Shortages remain separate from the net. Unknown coverage stays unavailable.
- Printed pages use a white sheet, branded accents, repeated footers, and page counters. Font data and licenses ship locally.

## Verification

The full Python suite passed: 256 tests. JavaScript syntax checks passed for the published runtime, briefing renderer, and motion module. No test was skipped. The first test attempts encountered Windows temporary-directory permissions; a fresh temporary directory resolved the test environment issue.

The production build uses `/workforce-atlas`. Only `dataset_version` and `last_updated` changed in the two occupation JSON files. Occupation records, scores, prompts, model coefficients, and PLFS inputs remain unchanged. `build-sha256.json` records the final publish assets before the commit.

Browser checks covered 64/480/1,802 occupation scopes, Map/List, selected-state persistence after dimension changes, keyboard map navigation and visible focus, search preserving scope counts, modeled-demand suggestions, customized targets, scope metadata, report Back focus, and the mobile footer version. At a 360px viewport, document scroll width and client width both measured 345px. Report preview measured 321px with no horizontal overflow. No warning or error appeared in the checked browser journeys.

## Chrome PDF evidence

`atlas.html`, `scenario.html`, and `gap.html` capture the actual final report-preview DOM. Scenario and gap use the 5 MT Mixed preset customized to 10 MT in 2030. The enlarged role table in `pagination-test.html` forces a page break.

Google Chrome 153 printed the captured HTML using its native headless PDF renderer. [Chrome documents this print interface](https://developer.chrome.com/docs/automation-and-testing/headless-cli). Commands used `--headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=3000 --print-to-pdf=<output>`, with an isolated temporary profile. The native Save as PDF dialog was not clicked through automation; the actual Chrome print engine produced these PDFs.

| Report | A4 pages | Result |
| --- | --- | --- |
| Atlas | 2 | Pass |
| Scenario | 2 | Pass |
| Supply and demand | 2 | Pass |
| Enlarged pagination fixture | 3 | Pass |

All nine final pages were inspected. `scripts/verify_briefing_pdf.py` checks text against the source HTML. Each `*-check.json` records complete rows, heading/opening-content grouping, repeated table headers, compact sections, notes, page bounds, branded footer, page counter, embedded fonts, and the clickable methodology link. Every check passed.

Chrome testing exposed a missing first-page footer with a negative fixed offset. The footer now uses the printable area, with cloned bottom padding reserving space on every page. The variable JetBrains font rendered as anonymous Type 3 PDF glyphs; a static regular instance now embeds by name. A fallback font supplies the H2 subscript missing from that font subset. Mukta carries the wordmark and body text.

## Independent review

`opus-release-review.md` is the unchanged final assessment from `claude-opus-5-5`. It returned SHIP with no P0, P1, or concrete P2 blocker. The reviewer inspected current source and all nine report-page images. Root ran the tests and live local browser checks separately. The review receipt is `opus-release-record.json`.

The older review files one directory above remain historical. Their blockers are closed by this release evidence. Diagnostic `baseline-*` and `footer-*` files are temporary experiments and are excluded from the release commit.

## Boundaries

This release does not recollect MoSPI data or change the survey vintage. The prior refresh assessment remains in `../mospi-refresh.md`. HyGOAT website routing remains a separate integration described in `../hygoat-integration.md`.

No physical-device performance profile, screen-reader session, or OS reduced-motion preference change was run. Keyboard motion cancellation and the reduced-motion CSS path remain checked in source. Unrelated README removal, the deleted historical spec, untracked instruction router, and bracketed note remain outside the release commit.
