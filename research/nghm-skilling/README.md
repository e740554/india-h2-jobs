# NGHM skilling audit: public-source research

This folder holds a public-source audit of skilling under India's National Green Hydrogen Mission (NGHM). It compares public money lines and targets with official counts of people trained or certified, and reconciles seven States against SIGHT Mode 1 awards.

**Disclosure.** The India H2 Workforce Atlas is a HyGOAT-branded open-source project built by HyGOAT and Ekavikalp Pvt Ltd. This audit is a public-source watchdog and method demo. It is not a government forecast. It is not a substitute for the Atlas demand or supply model, and Atlas occupation scores or modeled demand are not official trainee or placement counts.

## Files

| File | What it holds |
| --- | --- |
| [dossier.md](dossier.md) | The audit: source register (S1-S22), money versus outlay, people trained or certified, demand baselines, graveyard of dropped leads, open gaps, and the seven-State reconciliation. |
| [METHODOLOGY.md](METHODOLOGY.md) | Method and limitations of the audit. The Atlas methodology page carries a short version. |
| [source-inventory.md](source-inventory.md) | Every public source with its URL and the quoted facts used. Inventory date 28 November 2026 (Asia/Calcutta). |
| [states.csv](states.csv) | One row per State: Lok Sabha AU 478 Table 3 trained and certified counts, policy status, uniquely located SIGHT Mode 1 capacity from Lok Sabha AU 2849, and people per 1,000 TPA. The `sources` column carries the source URLs for each row. |
| [charts/states.png](charts/states.png) | AU 478 trained and certified counts against uniquely located SIGHT Mode 1 capacity, for the six States in AU 478 Table 3. Rendered from the site chart, in the Atlas colours and type. |
| [charts/money-targets-demand.png](charts/money-targets-demand.png) | Scheme outlay against reported utilisation (mixed NGHM and PMKVY funds), and the official people counts as separate, unmerged figures. |

## Rules this folder follows

- Public official sources only. Every figure keeps a link to its source page. A figure without a source link is dropped.
- Each official count keeps its own definition. The AU 478 trained and certified counts are not merged with the Annual Report, evaluation ToR or PIB certified totals.
- Public bodies are named. Official SIGHT awardees are named as they appear in Lok Sabha AU 2849. Private training providers are not named.
- No client, financial, credential or personal data. Draft RTI questions from the working notes are not included and have not been filed.

## Changes made on import

The working research was imported with these edits. No figure was added or changed.

- Private working links (internal tool threads) and local file paths were removed.
- Odisha Industrial Policy Resolution 2022 clauses and incentive figures were dropped from `dossier.md` and `states.csv`, because no public URL for that document was recorded.
- The `sources` column of `states.csv` now lists the source URL for each cited document.
- Lok Sabha AU 1258 links point to the direct answer PDF from the inventory.
- Lok Sabha AU 2849 links the answer PDF on sansad.in. Its annex was checked against the Mode 1 awards used here.
- The Rajasthan Green Hydrogen Policy 2023 and the Andhra Pradesh G.O.Ms.No.14 link copies of the official documents on the MNRE CDN. The Andhra Pradesh 2023 figures are marked historical: the Integrated Clean Energy Policy 2024 (G.O.Ms.No.37) replaced that policy.
- Telangana's AU 478 trained and certified cells are blank, not 0, because AU 478 Table 3 publishes no figure for Telangana.
- `charts/money-targets-demand.png` was redrawn in the Atlas design. Certified counts from different sources are separate bars, not one line. Utilisation is shown with the mixed NGHM and PMKVY footnote. The 2030 jobs comparison was removed from the chart.
- `charts/states.png` was redrawn in the Atlas design. It shows only the six States in AU 478 Table 3; Telangana, which is not in that table, stays in `states.csv` and the dossier text.
- Typographic quotes and dashes were converted to plain ASCII outside quoted titles.

## Checks

`tests/test_nghm_skilling_data.py` re-checks the State arithmetic in `states.csv`: female plus male equals the total, the six-State sums, the uniquely located Mode 1 totals and the people-per-1,000-TPA ratios. It also checks that every row cites at least one URL.

## Status

These files are source, not generated output. `build/build.py` reads `states.csv` to draw the chart and table on `/nghm-skilling/` and publishes a copy of it to `docs/nghm-skilling/states.csv`. The other files are not published to the site.
