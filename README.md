# India H2 Workforce Atlas

[![Tests](https://github.com/e740554/india-h2-jobs/actions/workflows/test.yml/badge.svg?branch=master)](https://github.com/e740554/india-h2-jobs/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Explore the occupations and skills behind India's hydrogen economy. The Atlas helps you compare roles, test workforce demand scenarios, and examine estimated worker supply.

Open the Atlas: [e740554.github.io/india-h2-jobs](https://e740554.github.io/india-h2-jobs/)

## What you can do

- Explore Roles: Search occupation profiles by role, sector, or code. Compare six relevance scores in a ranked List or Map, then open a role to see its details and reskilling pathways.
- Model Demand: Choose a hydrogen target, scenario, geography, and year. The Atlas estimates workers across occupations and project phases.
- Compare Supply: Compare modeled demand with estimated worker supply where the data supports it. A gap shows the difference between those two estimates.

The full Atlas has 1,802 scored occupation profiles from India's National Career Service. The hydrogen-sector view has 480 profiles. The default Focus View shows 64 profiles with H2 adjacency scores of at least 5. These are occupation profiles, not vacancies or certified workers.

## Start here

1. Open the [live Atlas](https://e740554.github.io/india-h2-jobs/) in Explore Roles. Search for a role or sector, switch between List and Map, and select a profile.
2. Open Model Demand. Choose a scenario, then change the hydrogen target, geography, or year to see how modeled worker demand changes.
3. Open Compare Supply to inspect the estimated gap for roles with supply coverage. Read the [methodology](https://e740554.github.io/india-h2-jobs/methodology/) before using a number in a decision.

You can download the current view, a full scenario snapshot, or a state summary as comma-separated values (CSV). The Atlas also offers a printable briefing for the current view.

## What the numbers mean

- Scores are six separate 0-10 AI-generated judgments about each occupation. H2 adjacency is one score, not an average. A score does not count workers, vacancies, or an individual's skills. An H2-ready label means an adjacency score of at least 7, not certification.
- Demand is a model estimate of workers for the selected hydrogen target, staffing assumptions, project phases, geography, and year. It is not observed hiring or an official forecast. Changing a scenario does not change an occupation's scores.
- Supply starts with the Periodic Labour Force Survey (PLFS) 2023-24 worker distribution by two-digit occupation subdivision. The Atlas allocates each subdivision estimate across profiles using model weights. These are not survey-measured counts for each occupation. The supply gap subtracts modeled demand from that allocated supply; it is not a vacancy count. A named cluster does not represent its whole state.

The [methodology](https://e740554.github.io/india-h2-jobs/methodology/) explains the six scores and calculation limits. The [assumptions register](docs/assumptions-register.csv) lists scenario coefficients, sources, and confidence notes. This dataset does not integrate the National Qualifications Register with occupation codes; see [data sources](DATASOURCES.md).

## Run locally

The repository includes the built site and data. You need Python 3 to serve it:

```bash
git clone https://github.com/e740554/india-h2-jobs.git
cd india-h2-jobs/docs
python -m http.server 8080
```

Open `http://localhost:8080`.

## Build and verify

Run these commands from the repository root. Install the pinned test and utility dependencies from [requirements.txt](requirements.txt). Node.js is needed for the tests and JavaScript syntax checks.

```bash
python -m pip install -r requirements.txt
python -m pytest
```

For a local build and preview, use an empty base URL. This output is for local use and must not be committed:

```bash
python build/build.py --base-url ""
cd docs
python -m http.server 8080
```

Return to the repository root before the production build. The committed `docs/` directory must use the production base URL:

```bash
python build/build.py --base-url "/workforce-atlas"
node --check web/main.js
node --check docs/main.js
git diff --exit-code -- docs web
```

The final diff command checks that generated output matches the committed source. It should be clean after generated changes are committed. See [TESTING.md](TESTING.md) for targeted checks and [CONTRIBUTING.md](CONTRIBUTING.md) for the contributor workflow.

## Source and data

Edit the frontend in [`web/`](web/) and the demand and supply model in [`model/`](model/). The [`build/`](build/) script creates the publishable [`docs/`](docs/) site and data. Do not hand-edit generated files in `docs/`. Raw-data ingestion and scoring live in [`scrape/`](scrape/), [`parse/`](parse/), [`tabulate/`](tabulate/), and [`score/`](score/). The score prompts live in [`prompts/`](prompts/).

The build uses National Career Service occupation records, AI-generated scores, scenario inputs, and PLFS 2023-24 supply allocations. Read [DATASOURCES.md](DATASOURCES.md) for source coverage and limits. The [assumptions register](docs/assumptions-register.csv) identifies the inputs behind scenario estimates.

The current dataset release is v1.5.0.1. See [CHANGELOG.md](CHANGELOG.md) for release history, [RUNBOOK.md](RUNBOOK.md) for recovery and publish steps, and [TODOS.md](TODOS.md) for follow-up work.

## Cite, contribute, and license

Use [CITATION.cff](CITATION.cff) for machine-readable citation metadata. The Atlas is an indicative research tool, not a government forecast. There is no minted digital object identifier (DOI).

Read [CONTRIBUTING.md](CONTRIBUTING.md) before changing source or generated output. Follow the [Code of Conduct](CODE_OF_CONDUCT.md), and report security issues through [SECURITY.md](SECURITY.md).

The code is licensed under [MIT](LICENSE). Built by [HyGOAT](https://hygoat.in) and [Ekavikalp Pvt Ltd](https://ekavikalp.com).
