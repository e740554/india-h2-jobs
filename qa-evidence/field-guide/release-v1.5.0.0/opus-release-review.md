SHIP for v1.5.0.0. I found no P0, P1 or concrete P2 blocker in this pass.

**Prior requirements, checked against source and renders**

1. **Map selection after redraw:** This passes. `buildTreemap` calls `updateSelectedRows()` at its end (`web/main.js.template:3167`). That function sets `.selected` and `aria-pressed` on each `#treemap rect[data-id]` (`:2813-2817`). The selected cell also stays the one cell in the tab order (`:3119-3122`). The CSS draws a 3px `--color-hy-dark` stroke on selected cells (`web/field-guide.css:115`).
2. **Keyboard focus and semantics:** This passes. The SVG is `role="group"` with an `aria-label` (`:3057-3058`). Each cell is a `rect role="button"` with an `aria-label` and one tab stop (`:3088-3099`, `:3117-3146`). Arrow, Home, End, Enter and Space are handled (`:3148-3166`). Focused cells get a 2px outline plus a 3px stroke (`field-guide.css:116`).
3. **Scenario suggestions:** This passes. In scenario mode the heading reads "Start with a role with the highest modeled demand". The ranking passes `demandResults` (`:2909-2914`).
4. **Methodology:** This passes. `web/methodology/index.html:258` says "Claude generates the six scores… These are AI-generated judgments, not survey measurements". A search for human-review or expert-review wording found no match.
5. **Briefing scope:**
   - `buildBriefingScopeLabel` (`:1337-1363`) defines the Focus, sector, all-sectors and scenario/gap scopes. The scenario/gap label also gives geography and year.
   - The model keeps the counts, the preset label and a separate actual target (`:1450-1462`).
   - The renders show "SCENARIO PRESET (TARGET CUSTOMIZED) 5 MT by 2030 (Mixed)" next to "H₂ TARGET 10.0 MT".
6. **Gap totals:** This passes.
   - `summarizeBriefingGaps` (`:1308-1335`) adds supply, demand and net only for rows where both values are finite.
   - Uncovered rows are counted separately. Uncovered demand becomes null when any value is unknown.
   - Shortages add up in `shortage_total`, so a surplus elsewhere does not cancel them.
   - The renderer labels the net as surplus, shortage or balanced, and it reports coverage and excluded demand (`web/briefing.js:189-230`).
   - `buildGapRecord` returns `supply: null` when supply is missing (`:1088-1096`). So missing supply is treated as uncovered and never becomes a balanced zero.
7. **Custom target:** This passes. The metadata label changes to "Scenario preset (target customized)" (`briefing.js:91`). The actual target is a separate row (`:93-94`).
8. **Printed reports:** This passes.
   - I read all nine PNGs: `atlas-1/2`, `scenario-1/2`, `gap-1/2` and `pagination-test-1/2/3`.
   - Every page shows the Hy/GOAT wordmark, Mukta body text, JetBrains Mono metadata, the repeating fixed footer and "n / N" page numbers.
   - On `pagination-test-2`, the table header repeats and rows are complete. I found no split rows and no heading alone at a page bottom.
   - The source matches this: `@page @bottom-right` counter, fixed footer with `box-decoration-break: clone`, `thead { display: table-header-group }`, `tr { break-inside: avoid }`, and `break-after: avoid-page` on headings (`web/briefing.css:205-268`, `:406-443`).
9. **Release metadata:** This is consistent. `VERSION`, `CITATION.cff:5,18` and `CHANGELOG.md:5` all say 1.5.0.0 with date 2026-09-26.

**Observations below the threshold (no action required for release)**

- The selected-cell stroke (#007a3d) on a top-band #00994C cell has about 1.5:1 contrast inside the cell. The outer 1.5px of the stroke falls on the light background between cells, so the selection stays visible.
- One report mixes number grouping. It shows "1,06,524" (Indian grouping) next to "178 of 1,802" (Western grouping, `en-US` at `:1341`).
- `#briefingSheet[hidden]` outranks the print `display:block` rule. So Ctrl+P from the app with no report open prints a blank page. This is outside the report flow.

**What I inspected:** the seven named runtime functions, the map CSS, the methodology text, the gap and scope parts of `briefing.js`, all of `briefing.css`, the `style.css` print block, the release metadata, the nine PNGs, and the names of the new briefing tests.

**Limits:**
- I did not run pytest, `node --check`, or the build parity check (`git diff --exit-code -- docs web`).
- I did not read the bodies of `tests/briefing_render_check.js` or `scripts/verify_briefing_pdf.py`.
- I did not open the PDFs, so I did not confirm that the fonts are embedded. The PNG glyphs look like Mukta and JetBrains Mono.
- I did not use a live browser, so the focus ring and redraw were checked in source only.
- The session-start git snapshot showed a clean `master` tree. The "uncommitted" target is therefore either already committed or the snapshot is stale. Confirm that the reviewed checkout is the one you release.
