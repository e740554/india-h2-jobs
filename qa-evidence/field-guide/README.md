# Field Guide refinement evidence

Date: 2026-09-25. Status: local implementation ready for inspection. Production release remains unperformed.

Update, 2026-09-26: review corrections and Chrome print verification are complete for v1.5.0.0. See [release evidence](release-v1.5.0.0/README.md). The record below describes the earlier implementation pass.

## Scope and ownership

- [x] `web/index.html`, `web/field-guide.css`, `web/_chunks/`: HyGOAT identity, hierarchy, scope distribution, progressive disclosure, responsive explorer.
- [x] `web/main.js.template`: ranked List view, map labels, score bands, selection and focus, report inputs and preview lifecycle.
- [x] `web/motion.js`, `web/motion.css`: input-aware motion using the Emil design-engineering guidance.
- [x] `web/briefing.js`, `web/briefing.css`: branded report content, accurate target metadata, A4 layout, page numbers, repeated wordmark, pagination rules.
- [x] `web/fonts.css`, `web/font-licenses.txt`: self-hosted Mukta and JetBrains Mono, with font licenses.
- [x] `web/methodology/index.html`, `web/about/index.html`: consistent shared brand; concise, corrected methodology.
- [x] `build/build.py`, `tests/test_build.py`, `tests/test_ui_logic.py`, `tests/test_briefing.py`: asset publication and regression checks.
- [x] `docs/`: regenerated publish assets using `/workforce-atlas`.
- [x] `DESIGN.md`, `docs/dev/lessons.md`, this evidence directory: current contract, report-pagination lesson, source assessments.
- [ ] MoSPI data replacement, release/version bump, website edits, commits, pushes, and production deployment. These were not performed.

The initial README change, deleted historical spec, untracked AGENTS file, and stray bracketed Markdown file remain untouched.

## Verification

The full Python suite passed: **249 tests in 9.04 seconds**. JavaScript syntax checks passed for the generated runtime, motion module, and report renderer. `git diff --check` passed. Windows emitted line-ending notices, not whitespace errors.

Model inputs, prompts, scores, generated occupation JSON, supply JSON, H2-ready CSV, and assumptions CSV have no content diff from HEAD. A second production-base build changed none of the 17 checked publish files (SHA-256 comparison).

Chrome review covered default desktop Map, mobile List, 64/480/1,802 scopes, search and empty results, score changes, role selection, focus return, related-role links, scenario/cluster/year controls, gap mode, and the maritime lens. Search preserves scope metrics. At 360px, the page has no horizontal overflow and Map/List controls are 44px high. Pointer mode uses a 200ms active indicator; keyboard mode computes a zero-second transition. Reduced-motion behavior was checked in source; OS preference emulation was not available.

The current-view CSV downloaded successfully and contained 480 rows and 19 columns. This existing export describes the loaded dataset, not the search-filtered 64-role focus view.

The methodology has 552 visible article words, excluding closed details. It preserves all 13 original anchors. It removes claims that contradicted the scoring and supply code.

## PDF evidence

`reports/atlas.html`, `reports/scenario.html`, and `reports/gap.html` capture the actual report-preview DOM. The report uses the same print styles as the website. Scenario and gap samples deliberately use the 5 MT preset with a custom 10 MT target for 2030. Both actual and preset values appear correctly.

Reference PDFs are in `output/pdf/`. WeasyPrint 70.0 rendered them from the captured HTML and project styles. Its Windows executable came from the official release; SHA-256 matched `1f62721d818f963c3eb82e92ba0851e31d0fc0550224e5eb4c073cb295bc4f3d`. No online document converter received project data.

Each sample has two A4 pages. Every page was rasterized and inspected. Section headings remain with their introductions and opening content. Rows remain complete. The short gap and pathway sections stay together. Source notes, page counters, and the two-colour HyGOAT footer remain readable. `reports/page-check.json` records page boundaries.

The CSS repeats table headers when tables cross pages. A separate enlarged-type pagination fixture forced the occupation table across two pages. Its second page repeats the column header and keeps complete rows. Both stress pages were inspected. The browser preview and report controls worked. The native Chrome Save as PDF dialog was not completed through automation; these PDFs are reference-renderer evidence, not Chrome-generated files. WeasyPrint reports unsupported screen-only selectors and print-colour/clip properties. They do not change the inspected report pagination.

## Independent review and limits

Parallel agents reviewed runtime behavior, methodology accuracy, motion, report data, MoSPI freshness, and website architecture. Accepted findings fixed keyboard focus return, list-to-list role links, touch targets, touch hover, and missing custom-target report metadata. Root read every accepted implementation diff.

Two Claude Opus consultations were attempted through the local CLI. Both returned the subscription session limit, resetting at 23:00 Asia/Kolkata. No Claude approval is claimed.

On 2026-09-26, the requested `claude-opus-5-5` adversarial review completed. See the [verified findings](opus-review-triage.md) and [unchanged Opus report](opus-5.5-adversarial-review.md). The verified verdict is NO-SHIP: five P2 corrections and native Chrome PDF verification remain. This later review changed evidence documents only.

The supplied HyGOAT brand files, print macros, chart style, and showcase deck informed the work. Current brand tokens take priority over older dark/neon showcase treatments. External references included [Our World in Data's chart redesign](https://ourworldindata.org/redesigning-our-interactive-data-visualizations) and [Pentagram's Sustainability Solutions Group identity](https://www.pentagram.com/work/sustainability-solutions-group).

See `mospi-refresh.md` for the source-refresh decision and `hygoat-integration.md` for the website integration steps. The local preview runs at `http://127.0.0.1:8082/workforce-atlas/`.
