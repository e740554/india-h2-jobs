# India H2 Workforce Atlas

[![Tests](https://github.com/e740554/india-h2-jobs/actions/workflows/test.yml/badge.svg?branch=master)](https://github.com/e740554/india-h2-jobs/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An open-source occupation atlas and scenario engine for India's green hydrogen transition. It translates hydrogen production targets into occupation-level workforce demand using NCS occupation records, scored relevance dimensions, archetype staffing coefficients, cluster distribution, timeline phasing, and reskilling pathway mappings.

**Live atlas:** [hygoat.in/workforce-atlas](https://hygoat.in/workforce-atlas)  
**Mirror:** [e740554.github.io/india-h2-jobs](https://e740554.github.io/india-h2-jobs/)

## Current Scope

The current build ships:

- 1,802 scored occupations from the National Career Service source data
- a default focus view of ~64 high-relevance occupations (H2 Adjacency >= 5), expandable to 480 H2-sector roles and the full 1,802-occupation dataset
- Atlas, Scenario, and Gap modes with ranked List and D3 Map views
- indicative PLFS 2023-24 subdivision-allocated supply estimates for Gap mode
- multi-archetype scenarios spanning production, downstream ammonia, and dedicated RE
- geography filters across hydrogen clusters and cluster-based state rollups
- annual timeline snapshots with phase-based recoloring
- sidebar reskilling pathways with overlap, duration, cost, and bridging skills
- `?lens=maritime` URL deep-link for sector-specific views
- current-view, full-snapshot, and per-state summary CSV exports
- a HyGOAT-branded PDF / print briefing with scope, source notes, and pagination controls
- a published assumptions register listing every model coefficient with its source
- `/methodology/` and `/about/` static pages with shared atlas chrome
- machine-readable citation metadata in `CITATION.cff` and a "How to cite" block on `/methodology/`

## What It Does

1. Scrapes occupation records from India's National Career Service portal.
2. Scores each occupation on six hydrogen-relevance dimensions.
3. Builds a default H2-relevant occupation atlas plus a full all-occupation dataset.
4. Models workforce demand from hydrogen targets through asset archetypes and project phases.
5. Distributes demand across hydrogen clusters and state rollups.
6. Generates year-by-year workforce snapshots from `start_year` to `target_year + 5`.
7. Shows inbound and outbound reskilling pathways for occupations in the sidebar.
8. Exports structured CSVs for downstream policy and planning analysis, plus a print-ready briefing sheet for the current view.

## Core Data And Runtime Model

The scenario engine uses this chain:

```text
target MT
-> archetype units
-> per-coefficient raw demand
-> occupation allocation by relevance weights
-> cluster distribution by archetype affinity
-> annual timeline snapshots by phase
-> optional supply-gap comparison and pathway summaries
```

Primary model/runtime assets:

- `model/archetypes.json`: staffing archetypes and per-phase coefficients
- `model/scenarios.json`: preset scenarios with `start_year` and `target_year`
- `model/clusters.json`: hydrogen clusters and cluster-based state groupings
- `model/pathways.json`: occupation-to-occupation reskilling pathway mappings
- `model/plfs_supply.json`: PLFS 2023-24 NCO 2-digit subdivision supply shares and indicative headcounts
- `model/compute.py`: core Python demand engine
- `model/clusters.py`: cluster distribution helpers
- `model/timeline.py`: annual snapshot helpers
- `model/pathways.py`: pathway lookup and reskillable supply helpers
- `web/main.js.template`: browser runtime mirroring the Python model logic

## Quick Start

Prebuilt data ships with the repo.

```bash
git clone https://github.com/e740554/india-h2-jobs.git
cd india-h2-jobs/docs
python -m http.server 8080
# Open http://localhost:8080
```

## Rebuild From Source

To regenerate the published/frontend assets:

```bash
python build/build.py --base-url "/workforce-atlas"
```

That rebuilds:

- `docs/index.html`, `docs/methodology/index.html`, `docs/about/index.html`
- `docs/main.js`
- `docs/style.css`
- `docs/occupations.json`
- `docs/occupations-all.json`
- `docs/score-details.json`
- `docs/h2-ready-occupations.csv`
- `docs/assumptions-register.csv`
- published copies of the `model/*.json` inputs
- synced dev copies in `web/`

The generated bundle resolves data and in-app documentation links relative to the
current page. It therefore supports both the canonical URL and the GitHub Pages
mirror without a separate publish artifact.

For a full pipeline rebuild from raw data, see the source directories below plus [DATASOURCES.md](DATASOURCES.md).

## Repository Layout

```text
india-h2-jobs/
|- scrape/          NCS and labour-data ingestion helpers
|- parse/           Raw-to-structured occupation transforms
|- tabulate/        Structured JSON to tabular exports
|- score/           LLM scoring pipeline
|- model/           Demand, cluster, timeline, pathway, and supply engines
|- build/           Static site build and data sync pipeline
|- web/             Frontend source of truth (templates, chunks, CSS, JS template)
|- web/_chunks/     Shared HTML includes (nav, footer) resolved at build time
|- docs/            Generated publish output
|- scripts/         QR generator, smoke tests, and utility scripts
|- tests/           Pytest suite and Node parity harness
```

Important files:

- `web/index.html`
- `web/style.css`
- `web/main.js.template`
- `tests/parity_check.js`
- `docs/superpowers/specs/2026-03-30-phase3-geography-timeline-pathways-design.md`

## Testing

Run the full suite:

```bash
python -m pytest
```

Useful targeted checks:

```bash
python -m pytest tests/test_parity.py tests/test_ui_logic.py tests/test_csv_export.py
python build/build.py --base-url ""
node --check web/main.js
node --check docs/main.js
```

See [TESTING.md](TESTING.md) for the current test layers.

## Data Sources

Current production data is built primarily from:

- NCS portal occupation records
- scored occupation relevance dimensions
- archetype staffing coefficients
- scenario presets
- cluster affinity mappings
- pathway mappings

PLFS supply is checked in at NCO 2-digit subdivision level and allocated across occupations by model weights. Treat Gap mode as indicative, not occupation-observed. PLFS unit-level microdata integration remains a post-WHS rebuild.

NCVET/NQR is not integrated. A 2026-07 spike scraped 295 H2-relevant qualifications from the National Qualifications Register and found no join key: neither the NQR qualification records nor the official NCVET mapping PDF carries an NCO-2015 code, and no crosswalk exists in this repo. See [DATASOURCES.md](DATASOURCES.md) and `plans/009-spike-report.md`.

Every coefficient the model multiplies by is published with its source, source type, and confidence in `docs/assumptions-register.csv`, regenerated on every build.

## Documentation

- [CHANGELOG.md](CHANGELOG.md): release-by-release shipped changes
- [CONTRIBUTING.md](CONTRIBUTING.md): contributor workflow, tests, and publish expectations
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md): contributor behavior expectations
- [SECURITY.md](SECURITY.md): how to report vulnerabilities privately
- [TESTING.md](TESTING.md): test layers and verification commands
- [DATASOURCES.md](DATASOURCES.md): upstream source coverage and scraping notes
- [DESIGN.md](DESIGN.md): UI system and visual language
- [URL_FREEZE.md](URL_FREEZE.md): canonical URL snapshot for launch windows
- [RUNBOOK.md](RUNBOOK.md): bus-factor recovery, build, deploy, and rollback procedures
- [TODOS.md](TODOS.md): current backlog and follow-up work

## Release History

| Version | Date | Scope |
|---------|------|-------|
| `v1.5.0.0` | 2026-09-26 | HyGOAT Field Guide: ranked List and Map views, clearer scope and modeled units, branded PDF briefings, concise methodology with AI scoring provenance, input-aware motion, and covered-population gap totals |
| `v1.4.5.0` | 2026-07-28 | Usability: occupation search by title/NCO code/sector filtering the render rather than the scope, search-aware empty states with pre-checked tier escalation, keyboard- and AT-reachable gap footnote, duplicated phase legend removed, tier-accurate loading copy, display tracking, touch hover gating |
| `v1.4.4.0` | 2026-07-28 | Institutional credibility: `CITATION.cff` and methodology cite block, briefing print view, assumptions register export, state summary export with honest cluster-rollup labeling, NQR/NCVET join spike |
| `v1.4.3.2` | 2026-07-15 | Summary freshness badge bound to release metadata, preventing footer/badge version drift |
| `v1.4.3.1` | 2026-07-15 | Portable canonical/mirror asset loading, deterministic CSV line endings, production-build CI parity, and dual-URL deployment smoke coverage |
| `v1.4.3.0` | 2026-05-14 | PLFS 2023-24 Table 25 subdivision supply artifact, supply-backed indicative gap activation, supply CSV fields, and explicit non-unit-microdata caveats |
| `v1.4.2.1` | 2026-05-11 | Build-time HTML chunk includes (`web/_chunks/`); shared nav/footer resolved at build time with `{{var}}` substitution |
| `v1.4.2.0` | 2026-05-11 | WHS Rotterdam 2026 launch: `/methodology/` and `/about/` pages, `?lens=maritime`, freshness badge, low-sample tooltip, URL freeze, runbook, QR assets, smoke tests |
| `v1.4.1.0` | 2026-03-31 | Focus-view default (~64 occupations), 3-state progressive disclosure, treemap keyboard nav, sidebar header accent, pathway CTA, skill pills, gap tab restyle |
| `v1.4.0.0` | 2026-03-30 | Phase 3: geography filters, timeline phasing, pathways, and expanded exports |
| `v1.3.0.0` | 2026-03-30 | Phase 2: multi-archetype scenarios, supply-gap mode, PLFS baseline, and gap sidebar |
| `v1.2.0.0` | 2026-03-30 | Phase 1: scenario engine, archetypes, parity checks, and demand-mode treemap |
| `v1.1.1.0` | 2026-03-30 | Test framework, CI, `TESTING.md`, `TODOS.md`, and formal version/changelog tracking |
| `v1.0.0.0` | 2026-03-29 | Public OSS atlas baseline with 1,802 scored occupations, GitHub Pages publish layout, and contributor docs |

Historical note: the repo already had a `v1.1` branch marker, but the formal tagged release line starts at `v1.1.1.0`. The README and changelog now reflect that explicitly.

## Roadmap Status

- **Phase 1**: shipped. Single-archetype scenario engine and treemap demand mode.
- **Phase 2**: shipped. Multi-archetype scenarios and supply-gap mode.
- **Phase 3**: shipped. Geography filters, timeline phasing, and reskilling pathways.

Current follow-up work is mainly dataset enrichment and UI polish rather than missing Phase 3 functionality.

## Contributing

- Edit source files in `web/`, `model/`, `build/`, and the pipeline directories.
- Do not hand-edit generated assets in `docs/`.
- Rebuild with `python build/build.py --base-url "/workforce-atlas"` before opening a PR when published output changes.
- Keep README/spec/testing copy aligned with the checked-in dataset and runtime behavior.
- Use the issue and PR templates for public contributions, and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Report security issues privately per [SECURITY.md](SECURITY.md), not through public issues.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contributor workflow.

## Citing

Suggested citation:

> Ekavikalp Pvt Ltd (Sharma, E.). India H₂ Workforce Atlas, dataset v1.5.0.0, updated September 2026. https://hygoat.in/workforce-atlas

Machine-readable citation metadata (BibTeX, CFF) is available in [CITATION.cff](CITATION.cff). No DOI is minted yet; the `doi:` field is deliberately commented out rather than guessed.

The atlas is an indicative research tool, not an official government forecast. Every coefficient behind a published number is listed with its source in [`docs/assumptions-register.csv`](docs/assumptions-register.csv).

## License

MIT. See [LICENSE](LICENSE).

## Credits

Built by [HyGOAT](https://hygoat.in) and [Ekavikalp Pvt Ltd](https://ekavikalp.com).
