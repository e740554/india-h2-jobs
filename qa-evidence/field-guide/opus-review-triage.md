# Verified Opus 5.5 review

Date: 2026-09-26. Baseline: `6c587d1812699dcb9dc6920043f84202beb199d4` plus the local Field Guide changes.

Closure: the findings below describe the pre-fix snapshot. The [v1.5.0.0 evidence](release-v1.5.0.0/README.md) records the fixes, Chrome PDFs, and final Opus SHIP review.

NO-SHIP for production. Five P2 corrections remain. Native Chrome PDF pagination also needs verification. No P0 or P1 defect was confirmed.

This review changed evidence documents only. It did not change implementation, datasets, generated assets, or deployment state.

## Review record

Claude Code 2.1.283 ran the explicit model `claude-opus-5-5`. The returned model usage confirms that model.

The brief requested one adversarial pass for P0-P2 findings, with at most 12 findings. It prohibited edits and fixes. The first pass used only Read, Grep, and Glob in plan permission mode. It inspected source and eight report-page images. It reached its 24-turn limit before producing its final report. A finalization pass received the collected source and image evidence with tools disabled. That pass returned a successful final report. This was not a second investigation or repair loop.

The [original Opus report](opus-5.5-adversarial-review.md) is preserved unchanged. Its conclusions require the dispositions below. Opus did not execute browser journeys or tests. Root independently checked the claims against source, the local Chrome preview, rendered PDF evidence, and targeted tests.

## Confirmed corrections

### 1. P2: Map selection has no persistent tile marker

`web/field-guide.css:115` defines a selected rectangle style. `web/main.js.template:2739` updates list rows only. `selectOccupation` calls that function at line 3552 without updating map rectangles.

In Chrome, selecting Chemical Engineer, Petroleum opened its details. The matching tile retained a white 1px stroke and no class. The map contained zero `rect.selected` and zero highlighted rectangles. Focus moved to `sbTitle`, leaving no visible selection marker on the map.

Correction: apply and restore the selected state on map rectangles when selection or rendering changes.

### 2. P2: Methodology omits AI scoring provenance

`web/methodology/index.html:258` refers to prompts without identifying the language-model scoring process. `score/config.py:3` and `score/score.py:1` identify Claude Code as the scoring mechanism.

Correction: plainly identify the scores as Claude-generated judgments, fixed in the published dataset. Do not restore claims about human review or exact model-version pinning without supporting records. Opus's proposed replacement includes those unverified claims.

### 3. P2: Exported reports omit the scope definition

`web/main.js.template:4098` collects report inputs without `viewTier` or the total profile count. `web/briefing.js:83` renders mode and geography, but no focus/sector/all scope qualifier.

The default Atlas preview reported 64 occupations. Its metadata did not identify the Focus view, the H2 adjacency threshold of 5, or the 1,802-profile dataset. A reader cannot recover that scope from the exported document alone.

Correction: include the selected scope and its definition in the report model and metadata.

### 4. P2: Scenario suggestions mislabel a demand ranking as relevance

`web/index.html:149` always says "Start with a high-relevance role". `web/main.js.template:2833` passes modeled demand into `rankOccupations`, which sorts by demand at line 1569.

Chrome reproduced this heading in Model Demand mode above the highest-demand roles.

Correction: label scenario suggestions by modeled demand. Keep relevance wording for the Atlas ranking.

### 5. P2: The report does not explain the gap sign

`web/briefing.js:184` labels the value "Net gap (covered occupations)". `web/main.js.template:1099` calculates supply minus demand. Positive values therefore mean surplus, but the report does not state that direction.

Correction: label the direction explicitly. If the net value remains, explain that shortages in individual occupations can coexist with an aggregate surplus.

The supplied sample is arithmetically consistent: 25,407,760 minus 106,524 equals 25,301,236. A net sum is not inherently contradictory or mathematically wrong. This finding is P2, not the P1 assigned by Opus.

## Disposition of all seven Opus findings

| Opus item | Verified disposition |
| --- | --- |
| 1. Gap report, P1 | Accept direction ambiguity as P2. Partial-coverage arithmetic is a real pre-existing edge case, described below. The current sample reconciles. |
| 2. Workers and suggestions, P2 | Accept the suggestion heading. Reject the claim that only an aria-label identifies modeled values: visible map/list captions already do so. |
| 3. Map selection, P2 | Confirmed in source and Chrome. |
| 4. Scoring provenance, P2 | Confirmed. Do not add unsupported review or model-pinning claims from the suggested fix. |
| 5. Paper background, P2 | Observed, but below the threshold. The paper panel causes no content loss. The brand source does not establish the claimed violation. Cosmetic P3. |
| 6. Report metadata, P2 | Accept missing scope definition. Preset and actual target are already separately labeled. Adding "customized" is optional wording. |
| 7. Native Chrome print, P2 | Retain as a release verification gap. No native-print pagination defect has been demonstrated. |

### Pre-existing partial-coverage calculation

`collectBriefingGapSummary`, at `web/main.js.template:4056`, adds demand for every record. It adds supply and gap only where supply exists. The same calculation exists in baseline HEAD.

A synthetic reproduction used a surplus record (supply 100, demand 20), a shortage record (5, 30), and an uncovered record (null, 50). The function returned supply 105, demand 100, and gap 55. Supply minus all demand is 5. The report needs aligned populations if incomplete coverage occurs.

All 1,802 published occupation records currently contain a non-null `supply_estimate`. The supplied report sample reconciles. This evidence does not rule out incomplete coverage in other modeled states. Track the edge case separately from defects introduced by this redesign.

## Verification and unresolved checks

The affected tests passed: `tests/test_briefing.py`, `tests/test_build.py`, and `tests/test_ui_logic.py`. They contain 104 test functions. The run disabled external pytest plugin autoload and used a temporary cache and base directory. Syntax checks passed for `docs/main.js`, `docs/briefing.js`, and `docs/motion.js`.

SHA-256 comparison against the pre-review manifest found zero changes under `web/`, `build/`, and `tests/`. Existing unrelated working-tree changes remain untouched.

Root resolved these tentative Opus concerns:

- No remaining calls reference the removed `recolourTreemap` or `renderBriefingSheet` functions.
- Scoring configuration defines six independent dimensions. Transition demand is a rating, not modeled headcount. Published data has no separate H2-frontier records.
- All published `supply_sample_count` values are absent. No current record triggers the low-sample marker.
- Global border-box sizing exists at `web/style.css:61`. At a 360px viewport, report preview scroll width equaled client width: 345px.
- The mobile footer visibly retains Dataset v1.4.5.0 after the summary badge is hidden.
- The current score and phase palettes provide six-digit hexadecimal colors to the contrast helper.

The three reference PDFs each contain two A4 pages. Every page has the HyGOAT wordmark and dataset footer. These files came from WeasyPrint 70. They do not verify Chrome Save as PDF. Native Chrome output must still be checked for heading orphans, repeated table headers, complete rows, footer placement, and page numbers. Include the enlarged pagination fixture in that check.

Screen-reader ownership and focus for the SVG map, OS reduced-motion behavior, and full-map performance on a representative mobile device remain unverified. Opus did not inspect the desktop/mobile screenshots. Those limits are not asserted as defects.

Review artifacts: this verified report, the unchanged Opus report, and `opus-review-record.json`. No deployment or implementation approval is implied.
