# Adversarial review: Workforce Field Guide redesign (uncommitted, baseline `6c587d1`)

## Verdict

**NO-SHIP.** This covers the downloadable Workforce Briefing and the Field Guide surfaces changed by this diff. The gap report prints a large signed "net gap" with no stated direction, built from inconsistent totals. There is also no evidence yet for the print path the product actually uses: native Chrome print.

The rest of the redesign could ship after the P2 items. The HyGOAT wordmark, the report structure, the omitted-row counts, and the separation of scores from modeled demand in the report are largely sound.

---

## Findings

### 1. P1: The gap report's "Net gap" hides whether it is a shortage or surplus, and nets unlike totals

- **Source:**
  - `web/briefing.js:178-191` (renderer and labels)
  - `web/main.js.template:4056-4075` (`collectBriefingGapSummary`)
  - `web/main.js.template:1359-1367` (model passthrough)
  - `web/main.js.template:1100` (sign convention: `gap > 0 → "surplus"`)
  - `web/main.js.template:2382-2398` (in-app metrics use shortage count and largest shortage)
- **Evidence:** `gap-2.png` shows "Estimated supply 2,54,07,760 · Modeled demand 1,06,524 · Net gap (covered occupations) 2,53,01,236". The same values appear in `gap.html`.
- **Trigger:** Compare Supply, 5 MT Mixed preset changed to 10 MT, 2030, then Export → Workforce Briefing.
- **Effect, proven from source:**
  1. **No direction.** A positive gap means surplus (`main.js.template:1100`), but the report never says "surplus" or "shortage". A reader of an H₂ workforce briefing can easily take a 2.53-crore "gap" as a shortage.
  2. **Shortages are netted away.** Per-occupation gaps are summed across 178 occupations, so shortages are cancelled by very large allocated surpluses. The in-app view reports "Occupations in Shortage" and "Largest Shortage" instead. The report carries neither, so the downloadable document can contradict the screen it was exported from.
  3. **Mixed totals.** `demandTotal` adds demand for every occupation that has a gap record. `supplyTotal` and `gapTotal` only add occupations with `record.supply != null`. Only the gap label says "(covered occupations)". When coverage is partial, the three printed figures no longer reconcile (supply − demand ≠ gap). In this sample they happen to reconcile (25,407,760 − 106,524 = 25,301,236), so the mismatch is latent.
- **Why it matters:** This is the headline figure of a HyGOAT-branded downloadable report. It is materially misleading about shortage versus surplus, and it disagrees with the app's own gap metrics. The calculation predates this diff; the new label and presentation are what this diff adds.
- **Minimal fix:**
  - Restrict demand to covered occupations too, or label it and report uncovered demand separately.
  - Replace "Net gap" with the shortage count and total shortage for covered occupations, matching the app metrics.
  - If a net figure stays, state its direction ("Estimated surplus").
  - Add a `briefing.js` render test that checks a mixed shortage/surplus set with partial coverage.

### 2. P2: Scenario and list labels call modeled demand "workers", and scenario suggestions are called "high-relevance"

- **Source:** `web/main.js.template`, as added in the diff:
  - Caption: "Each row shows workers for one occupation." (diff l.1035)
  - List value: `value.toLocaleString() + " workers"` (diff l.1088-1091)
  - Map cell metric: `"… workers"` (diff l.1223-1225)
  - `renderSuggestedOccupations` ranks by `demandResults` in scenario mode (diff l.1148-1163), but the heading stays "Start with a high-relevance role" (`web/index.html`, diff l.789)
  - Report column `Workers`: `web/briefing.js:126`
- **Trigger:** Model Demand, List view (the default at ≤640px), or Map view with large cells.
- **Effect:** Visible labels read "2,841 workers", which looks like current employment. Only the aria-label says "modeled workers". In scenario mode, the "high-relevance" suggestions are really the highest modeled-demand roles, so a demand ranking is presented as relevance.
- **Why it matters:** The brief requires score and worker meanings to stay distinct. DESIGN.md says "Scores, modeled demand, and allocated supply keep distinct labels", and these labels don't.
- **Minimal fix:**
  - Use "modeled workers" in the visible list, cell, and caption text, and "Modeled workers" in the report column.
  - Change the suggestion heading by mode, e.g. "Highest modeled demand".

### 3. P2: The selected occupation has no visible state in Map view

- **Source:** `web/field-guide.css:115` styles `#treemap rect.selected`, but nothing adds `.selected` to a rect. The only toggle is on list rows (`main.js.template:2740-2744`). `.highlight-cell` is only added by `highlightCell()` from upskill items (`main.js.template:3159-3166`). `buildTreemap()` now also runs on every dimension change (diff l.1421, replacing `recolourTreemap`), which would clear any class-based mark.
- **Trigger:** Explore Roles, Map view, click a cell.
- **Effect:** The sidebar opens, but the map does not show which tile it describes. DESIGN.md says "A fixed green stroke or inset mark shows selection".
- **Why it matters:** The design contract claims a selection mark that isn't implemented. On a dense map, a reader loses the link between the spotlight panel and its tile.
- **Minimal fix:** In `selectOccupation` and after each `buildTreemap`, set the selected class on `#treemap rect[data-id=selected.id]`. Style it with a stroke that survives the white gutter, such as `--color-hy-dark` at 3px.

### 4. P2: The methodology no longer says the scores are AI-generated or depend on the model version

- **Source:** `web/methodology/index.html`, diff l.1906-1909 and l.1925-1930.
  - Removed: "Per-dimension scores are produced by Claude (Anthropic) … The founder reviews scores … pin, not refresh" and "Score reproducibility depends on prompt and model version…"
  - Added: "The six scores come from occupation-specific prompts, using role information and defined rating bands."
- **Trigger:** Read Methodology → "How scores and demand differ".
- **Effect:** The page no longer tells a reader that the six scores are language-model judgments, reviewed by a person and pinned to a model/prompt version.
- **Why it matters:** The brief requires "concise accurate methodology". Leaving out that scores are AI-generated removes the most important caveat for readers who might cite these ratings. Shortening the page is fine; dropping the provenance is not.
- **Minimal fix:** Add one sentence, for example: "Scores are generated by a language model (Claude) from these prompts, reviewed before release, and pinned to the dataset version; a re-scoring is a new dataset version."

### 5. P2: The printed report shows an off-white panel that stops mid-page on a white page

- **Source:**
  - `web/briefing.css:10, 15-16`: `#briefingSheet { background:#FAFAF8; print-color-adjust: exact }`
  - `web/style.css:1575-1587`: print sets `html, body { background:#fff }`. It also sets `#briefingSheet { background:#fff }`, but that loses to the later same-specificity rule in `briefing.css`.
  - `@page` has no background.
- **Evidence:** `atlas-2.png`, `scenario-2.png`, and `gap-2.png` show an `#FAFAF8` block that ends just below the notes, over a white page with white margins. `atlas-1.png` shows the tinted panel inside white margins.
- **Effect:** Every final page shows a visible tinted rectangle that stops partway down. With exact colour adjustment it prints as a grey box.
- **Why it matters:** Brand coherence is shown to be broken in the rendered output. DESIGN.md gives Paper `#FAFAF8` as the page and report background, not a partial panel.
- **Minimal fix:** In `@media print`, either set `#briefingSheet { background: transparent }` and keep a white page, or apply `#FAFAF8` to `@page`/`html, body` so it fills the whole sheet. Remove the stale `briefing-*` print block in `style.css:1566-1639`, which now conflicts.

### 6. P2: Report metadata leaves out qualifiers the reader needs to interpret the numbers

- **Source:** `web/main.js.template:4098-4131` (`collectBriefingInput`) and `web/briefing.js:82-96, 104-115`.
- **Evidence:** `atlas-1.png` shows "View Atlas · Geography All India (National) · 64 Occupations in scope", with nothing saying 64 is the focus subset (H₂ adjacency ≥ 5) of 1,802 profiles. `scenario-1.png` and `gap-1.png` show "Scenario preset 5 MT by 2030 (Mixed)" next to "H₂ target 10.0 MT", with nothing saying the preset was customized.
- **Trigger:** Export a briefing from the default focus view, or after moving the MT slider away from the preset.
- **Effect:**
  - The Atlas report doesn't record `viewTier` (focus, sector, or all), so the same "Occupations in scope" figure can mean three different populations.
  - A scenario report shows a "5 MT" preset label beside a 10 MT target with no explanation.
- **Why it matters:** The brief requires metadata and scope that match. A shared PDF is read without the app, so the scope definition has to travel with it.
- **Minimal fix:**
  - Pass `viewTier` into the model and render a "Scope" meta item, e.g. "Focus: H₂ adjacency ≥ 5 (64 of 1,802)".
  - When `targetMt` differs from the preset, render "Scenario preset: 5 MT by 2030 (Mixed), target customized".

### 7. P2: No evidence for native Chrome print, the product's actual export path (verification gap)

- **Source:**
  - `web/briefing.css:378-413`: `@page @bottom-right` margin box; `.report-page-footer { position: fixed; bottom: -11mm }`
  - `web/briefing.css:184-193, 209-222, 234-247, 291-294`: `break-after: avoid-page` on headings, h3s, intros, and the first and last table rows
  - DESIGN.md itself says these checks are not claimed to have passed.
- **Evidence:** All report PNGs came from WeasyPrint 70, which fully supports margin boxes and `break-*: avoid`. The pagination fixture confirms the header repeats and no heading is orphaned *in WeasyPrint*: `pagination-test-2.png` repeats the header and the table note stays with the last row.
- **Why it matters:** "No orphaned section headings during download" is an explicit requirement, and it depends on Chrome's handling of:
  - `break-after: avoid` on flex/`div` headings
  - margin boxes, which need a recent Chrome
  - a fixed element offset into the page margin, which Chrome may clip or place differently

  Nothing supplied demonstrates any of these on the real Save-as-PDF path.
- **Minimal fix:** Produce Chrome headless `page.pdf()` (or print-to-PDF) captures for atlas, scenario, gap, and the enlarged pagination fixture. Check the footer and page count on every page, check for orphaned headings, and check that the header repeats. Add one automated Chrome PDF smoke test.

---

## UNVERIFIED (precise checks remaining; not claimed as defects)

1. **Removed functions may still be called.** Grep `web/main.js.template` for any remaining `recolourTreemap(` or `renderBriefingSheet(` call sites. Both functions were deleted in this diff, so any leftover call would throw a `ReferenceError` at runtime.
2. **Methodology claims changed direction:**
   - "H₂ adjacency is its own score. It is not the average of the six." The old text said it was the mean.
   - "This dataset has no separate H₂-frontier records." The old text described `H2-MAR-001` / `H2-RFNBO-001` codes.
   - Transition demand is now "likelihood of rising demand", where it was previously "projected net new positions".

   Check each against `score/`, `prompts/`, and the occupation data (grep `nco_code` for `H2-`).
3. **Low-sample tooltip may contradict the methodology.** The UI still renders "PLFS 2023-24 sample size <30, indicative only." (`main.js.template:3379-3386`), while the methodology now says "Subdivision sample counts are absent." Check whether any data record triggers the low-sample dot.
4. **Keyboard focus on map cells may be invisible.** `setFocusedCell` sets `stroke="white"` as an SVG attribute (`main.js.template:3048-3050`), but the CSS rules `#treemap rect { stroke:#fff; stroke-width:1 }` (`field-guide.css:114`, `style.css:497-502`) override presentation attributes. The rect is also white-on-white in the new 4px gutter. This likely predates the diff. Check in a browser whether Chrome's UA focus ring appears on focused `<rect>`s. Separately, the new `role="button"` rects sit directly inside `role="grid"` with no row/gridcell owners; test with NVDA or VoiceOver.
5. **Report preview may overflow horizontally.** `#briefingSheet` gets `width: calc(100% - 24px)` + 16px padding + 12px margin at ≤640px (`field-guide.css:320`). The `#briefingSheet *` border-box rule doesn't cover the sheet itself. Check whether `style.css` sets global `box-sizing: border-box`; if not, the mobile preview overflows by about 32px.
6. **Dataset version may be missing on narrower screens.** `.summary-meta { display:none }` at ≤1100px (`field-guide.css:197`) hides the only on-page version/update badge, while the methodology says "The page badge states the dataset version". Check whether `{{footer_secondary}}` shows the version at those widths.
7. **Label-fitting performance.** `wrapCellLabel` trims characters one at a time using `getComputedTextLength()` per cell. Profile a rebuild of the all-tier map (1,802 cells) on a mid-range mobile device, since every dimension change and search keystroke now triggers `buildTreemap()`.
8. **Colour helper assumes hex input.** `contrastTextColour` assumes `#rrggbb`. Confirm that `scoreColour` and `phaseColour` never return 3-digit hex, `var()`, or named colours; otherwise the maths produces `NaN` and the label silently falls back to ink.
9. **Desktop and mobile interaction checks:**
   - Initial List/Map choice at 640px
   - Focus return from Close and from the report Back button
   - Escape precedence when the report, menu, and Refine View are all involved
   - Mode indicator alignment after font load
   - Reduced-motion behaviour

   None of this was run in a browser.

---

## Files and pages inspected; limitations

- **Source:**
  - `implementation.diff` in full (DESIGN.md, build.py, tests, nav/footer chunks, about/index.html, index.html, main.js.template, methodology/index.html, style.css hunks)
  - `web/briefing.js`, `web/briefing.css`, `web/field-guide.css`, `web/motion.css`, `web/motion.js` in full
  - `web/main.js.template:1300-1409, 2600-2654, 3225-3269, 4030-4134`, plus targeted greps
  - `web/style.css:495-524, 1560-1639`
- **Rendered evidence:** all eight report PNGs (`atlas-1/2`, `scenario-1/2`, `gap-1/2`, `pagination-test-1/2`) and `reports/gap.html`.
- **Not inspected** (my evidence pass hit its tool limit):
  - `desktop.png`, `mobile.png`
  - `atlas.html`, `scenario.html`, `pagination-test.html`
  - the PDFs in `output/pdf/` and `pagination-test.pdf`
  - `fonts.css`, `font-licenses.txt`
  - the brand-authority files (`hygoat.md`, `design-system.md`)

  So I make no claims about on-screen layout or font licensing. Brand checks were made against the token values given in the brief.
- **Evidence limits:** No browser was run and no tests were executed. All report images are WeasyPrint renders of captured DOM, not native Chrome print output. The author's QA summary and earlier reviews were not read.