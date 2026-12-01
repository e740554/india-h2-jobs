"""Merge occupations + scores into final occupations.json and web assets.

Reads occupations.csv and scores.json, computes upskill paths and workforce gap,
writes occupations.json, CSV exports, and generates web/main.js from template.

Usage:
    python build/build.py                          # Default (empty base URL)
    python build/build.py --base-url "/india-h2-jobs"  # GitHub Pages
    python build/build.py --base-url "/workforce-atlas" # HyGOAT
"""

import argparse
import csv
import html
import json
import os
import re
import shutil
import sys
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from model.clusters import load_clusters, validate_cluster_affinities
from model.compute import load_archetypes, load_scenarios, sanitize_csv_value
from model.pathways import load_pathways, validate_pathways
from model.supply import allocate_supply, load_supply

PROJECT_ROOT = os.path.join(os.path.dirname(__file__), "..")
VERSION_FILE = os.path.join(PROJECT_ROOT, "VERSION")
CHANGELOG_FILE = os.path.join(PROJECT_ROOT, "CHANGELOG.md")


def load_release_metadata(version_file: str, changelog_file: str) -> tuple[str, str]:
    """Load the canonical version and its published date from release sources."""
    with open(version_file, encoding="utf-8") as f:
        version = f.read().strip()
    with open(changelog_file, encoding="utf-8") as f:
        changelog = f.read()
    match = re.search(
        rf"^## \[{re.escape(version)}\] - (\d{{4}}-\d{{2}}-\d{{2}})$",
        changelog,
        flags=re.MULTILINE,
    )
    if not match:
        raise ValueError(f"No release date found for VERSION {version} in {changelog_file}")
    return version, match.group(1)


DATASET_VERSION, DATASET_UPDATED = load_release_metadata(VERSION_FILE, CHANGELOG_FILE)
DATASET_UPDATED_LABEL = datetime.strptime(DATASET_UPDATED, "%Y-%m-%d").strftime("%B %Y")
MODEL_DIR = os.path.join(PROJECT_ROOT, "model")
MODEL_JSON_FILES = [
    "archetypes.json",
    "scenarios.json",
    "clusters.json",
    "pathways.json",
    "plfs_supply.json",
]
OCCUPATIONS_CSV = os.path.join(PROJECT_ROOT, "occupations.csv")
SCORES_FILE = os.path.join(PROJECT_ROOT, "scores.json")
DOCS_DIR = os.path.join(PROJECT_ROOT, "docs")
WEB_DIR = os.path.join(PROJECT_ROOT, "web")
CHUNKS_DIR = os.path.join(WEB_DIR, "_chunks")
OUTPUT_JSON = os.path.join(DOCS_DIR, "occupations.json")
OUTPUT_JSON_ALL = os.path.join(DOCS_DIR, "occupations-all.json")
OUTPUT_SCORE_DETAILS = os.path.join(DOCS_DIR, "score-details.json")
OUTPUT_CSV_H2 = os.path.join(DOCS_DIR, "h2-ready-occupations.csv")
TEMPLATE_FILE = os.path.join(WEB_DIR, "main.js.template")
STATIC_PUBLIC_FILES = [
    ".nojekyll",
    "style.css",
    "field-guide.css",
    "motion.css",
    "motion.js",
    "briefing.css",
    "briefing.js",
    "fonts.css",
    "font-licenses.txt",
    "hygoat-logo.svg",
    "vendor/d3.v7.9.0.min.js",
]
# Public research files published next to a page. Source paths are relative to
# the project root so research/ stays the single copy; targets are under docs/.
RESEARCH_PUBLIC_FILES = [
    ("research/nghm-skilling/states.csv", "nghm-skilling/states.csv"),
]
NGHM_STATES_CSV = os.path.join(PROJECT_ROOT, "research", "nghm-skilling", "states.csv")
# National totals published in Lok Sabha AU 478 Table 3 (14 States/UTs).
NGHM_AU478_NATIONAL_TRAINED = 8149
NGHM_AU478_NATIONAL_CERTIFIED = 7248


def load_nghm_table3_states(csv_path: str = NGHM_STATES_CSV) -> list[dict]:
    """Rows for States that appear in Lok Sabha AU 478 Table 3, in file order."""
    with open(csv_path, encoding="utf-8", newline="") as f:
        rows = [row for row in csv.DictReader(f) if row["au478_in_nghm_table"] == "yes"]
    if not rows:
        raise ValueError(f"No AU 478 Table 3 rows in {csv_path}")
    return rows


def _fmt_number(value) -> str:
    """Format a number with thousands separators, keeping published decimals."""
    number = float(value)
    return f"{int(number):,}" if number.is_integer() else f"{number:,}"


def _chart_bar(css_class: str, value: int, scale: int, label: str) -> str:
    width = round(100 * value / scale, 2) if scale else 0
    return (
        f'<div class="nghm-bar-line"><span class="nghm-track"><span class="nghm-bar {css_class}" style="--w:{width}%"></span></span>'
        f'<span class="nghm-val">{html.escape(label)}</span></div>'
    )


def render_nghm_states_chart(rows: list[dict]) -> str:
    """Render the State chart as plain HTML bars styled by the page CSS tokens.

    People and capacity have different units, so each gets its own panel and
    scale instead of a second axis. Every bar carries a text label.
    """
    people_scale = max(int(r["au478_trained"]) for r in rows)
    tpa_scale = max(int(r["sight_mode1_tpa_exclusive"]) for r in rows)
    summary = "; ".join(
        f'{r["state"]}: {int(r["au478_trained"]):,} trained, {int(r["au478_certified"]):,} certified, '
        f'{int(r["sight_mode1_tpa_exclusive"]):,} TPA'
        for r in rows
    )
    label = f"NGHM trained and certified counts and uniquely located SIGHT Mode 1 capacity by State. {summary}."
    lines = [
        f'<div class="nghm-chart" role="img" aria-label="{html.escape(label)}">',
        '  <div class="nghm-row nghm-row-head" aria-hidden="true"><span></span>'
        '<span>People, FY 2021-22 to 2025-26 (AU 478)</span>'
        '<span>Uniquely located SIGHT Mode 1 (AU 2849)</span></div>',
    ]
    for r in rows:
        trained, certified = int(r["au478_trained"]), int(r["au478_certified"])
        tpa = int(r["sight_mode1_tpa_exclusive"])
        lines.append(
            '  <div class="nghm-row">'
            f'<div class="nghm-state">{html.escape(r["state"])}</div>'
            '<div class="nghm-cell" data-label="People (AU 478)">'
            + _chart_bar("nghm-bar-trained", trained, people_scale, f"{trained:,} trained")
            + _chart_bar("nghm-bar-certified", certified, people_scale, f"{certified:,} certified")
            + '</div><div class="nghm-cell" data-label="Mode 1 (AU 2849)">'
            + _chart_bar("nghm-bar-capacity", tpa, tpa_scale, f"{tpa:,} TPA")
            + "</div></div>"
        )
    lines.append("</div>")
    return "\n".join(lines)


def render_nghm_states_table(rows: list[dict]) -> str:
    """Render the State table body and the six-State total row from the CSV rows."""

    def cell(value: str) -> str:
        return f'<td class="num">{html.escape(value)}</td>'

    body = []
    for r in rows:
        body.append(
            f'          <tr><th scope="row">{html.escape(r["state"])}</th>'
            + cell(_fmt_number(r["au478_trained"]))
            + cell(_fmt_number(r["au478_certified"]))
            + cell(f'{_fmt_number(r["au478_trained_female"])} / {_fmt_number(r["au478_certified_female"])}')
            + cell(_fmt_number(r["sight_mode1_tpa_exclusive"]))
            + cell(r["trained_per_1000_tpa"] or "n/a")
            + cell(r["certified_per_1000_tpa"] or "n/a")
            + cell(_fmt_number(r["electrolyser_mwpa_located"]))
            + "</tr>"
        )
    totals = {
        key: sum(float(r[key]) for r in rows)
        for key in ("au478_trained", "au478_certified", "sight_mode1_tpa_exclusive", "electrolyser_mwpa_located")
    }
    foot = (
        f'          <tr><th scope="row">{len(rows)} States, total</th>'
        + cell(_fmt_number(totals["au478_trained"]))
        + cell(_fmt_number(totals["au478_certified"]))
        + '<td class="num"></td>'
        + cell(_fmt_number(totals["sight_mode1_tpa_exclusive"]))
        + '<td class="num"></td><td class="num"></td>'
        + cell(_fmt_number(totals["electrolyser_mwpa_located"]))
        + "</tr>"
    )
    return (
        "        <tbody>\n" + "\n".join(body) + "\n        </tbody>\n"
        "        <tfoot>\n" + foot + "\n        </tfoot>"
    )


def render_nghm_share_note(rows: list[dict]) -> str:
    """Share of the AU 478 national trained and certified totals held by these States."""
    trained = sum(int(r["au478_trained"]) for r in rows)
    certified = sum(int(r["au478_certified"]) for r in rows)
    return (
        f"These {len(rows)} States hold {100 * trained / NGHM_AU478_NATIONAL_TRAINED:.2f}% of the national "
        f"trained count and {100 * certified / NGHM_AU478_NATIONAL_CERTIFIED:.2f}% of the certified count."
    )


def nghm_skilling_page_vars() -> dict[str, str]:
    """Build-time variables for nghm-skilling/index.html, all drawn from states.csv."""
    rows = load_nghm_table3_states()
    return {
        "nghm_states_chart": render_nghm_states_chart(rows),
        "nghm_states_table": render_nghm_states_table(rows),
        "nghm_share_note": render_nghm_share_note(rows),
    }


# Page variables computed when pages are resolved, not at import time.
PAGE_VAR_BUILDERS = {
    "nghm-skilling/index.html": nghm_skilling_page_vars,
}
# Pre-expanded blocks used as variable values in page templates.
# Kept as module-level constants so they are written once, not copy-pasted.
_MODE_TOGGLE_BLOCK = """\
      <div class="mode-toggle" id="modeToggle" role="group" aria-label="Explore the workforce">
        <button class="mode-btn active" data-mode="atlas" aria-pressed="true">Explore Roles</button>
        <button class="mode-btn" data-mode="scenario" aria-pressed="false">Model Demand</button>
        <button class="mode-btn" data-mode="gap" aria-pressed="false">Compare Supply</button>
      </div>"""

_DOWNLOAD_BLOCK = """\
      <div class="download-dropdown">
        <button class="btn-download" id="downloadBtn" aria-expanded="false" aria-controls="downloadMenu">Export <span aria-hidden="true">↗</span></button>
        <div class="dropdown-menu" id="downloadMenu">
          <a href="#" id="dlView">Current View Snapshot (CSV)</a>
          <a href="#" id="dlSnapshot">Full Scenario Snapshot (CSV)</a>
          <a href="#" id="dlStateSummary">State Summary (CSV)</a>
          <a href="#" id="dlFull">All Scored Occupations (CSV)</a>
          <a href="#" id="dlH2">H2-Ready Occupations (CSV)</a>
          <a href="#" id="dlBriefing">Workforce Briefing (PDF / Print)</a>
        </div>
      </div>"""

_FOOTER_SECONDARY_ATLAS = f"""\
    <div class="footer-row footer-row-secondary"><span id="footerVersion">Dataset v{DATASET_VERSION}</span> &middot; <span id="footerDate">Last updated {DATASET_UPDATED_LABEL}</span> &middot; <a href="https://github.com/e740554/india-h2-jobs" title="View source on GitHub">GitHub</a> &middot; MIT Licence</div>"""

_FOOTER_SECONDARY_STATIC = f"""\
    <div class="footer-row footer-row-secondary">Dataset v{DATASET_VERSION} &middot; Last updated {DATASET_UPDATED_LABEL} &middot; <a href="https://github.com/e740554/india-h2-jobs" title="View source on GitHub">GitHub</a> &middot; MIT Licence</div>"""

PAGE_VARS = {
    "index.html": {
        "rel_root": ".",
        "aria_atlas": 'aria-current="page"',
        "aria_methodology": "",
        "aria_about": "",
        "mode_toggle_block": _MODE_TOGGLE_BLOCK,
        "download_block": _DOWNLOAD_BLOCK,
        "footer_secondary": _FOOTER_SECONDARY_ATLAS,
        "dataset_version": DATASET_VERSION,
        "dataset_updated_label": DATASET_UPDATED_LABEL,
    },
    "methodology/index.html": {
        "rel_root": "..",
        "aria_atlas": "",
        "aria_methodology": 'aria-current="page"',
        "aria_about": "",
        "mode_toggle_block": "",
        "download_block": "",
        "footer_secondary": _FOOTER_SECONDARY_STATIC,
        "dataset_version": DATASET_VERSION,
        "dataset_updated_label": DATASET_UPDATED_LABEL,
    },
    "about/index.html": {
        "dataset_version": DATASET_VERSION,
        "rel_root": "..",
        "aria_atlas": "",
        "aria_methodology": "",
        "aria_about": 'aria-current="page"',
        "mode_toggle_block": "",
        "download_block": "",
        "footer_secondary": _FOOTER_SECONDARY_STATIC,
    },
    "nghm-skilling/index.html": {
        "dataset_version": DATASET_VERSION,
        "rel_root": "..",
        "aria_atlas": "",
        "aria_methodology": "",
        "aria_about": "",
        "mode_toggle_block": "",
        "download_block": "",
        "footer_secondary": _FOOTER_SECONDARY_STATIC,
    },
}

# H2-relevant NCS sectors (12 of 49)
H2_SECTORS = [
    "Hydrocarbon",
    "Chemical and Petrochemicals",
    "Power",
    "Iron and Steel",
    "Mining",
    "Capital Goods and Manufacturing",
    "Construction",
    "Plumbing",
    "Environmental Science",
    "Electronics and HW",
    "Logistics",
    "Shipping",
]

# Workforce gap formula inputs (spec section 3)
NGHM_TARGET_MMT = 5
LABOUR_INTENSITY = 500_000  # jobs per MMT (IEA Global Hydrogen Review 2023)
H2_ADJACENCY_THRESHOLD = 7.0


def load_occupations() -> list[dict]:
    """Load occupations from CSV."""
    occs = []
    with open(OCCUPATIONS_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Convert numeric fields
            for field in ["employment", "median_wage_inr", "formal_sector_pct"]:
                val = row.get(field, "")
                row[field] = int(float(val)) if val and val not in ("", "None") else None
            # Convert boolean fields
            for field in ["source_ncs", "source_plfs", "source_ncvet"]:
                row[field] = row.get(field, "False") == "True"
            occs.append(row)
    return occs


def load_scores() -> dict:
    """Load scores from JSON."""
    if not os.path.exists(SCORES_FILE):
        return {}
    with open(SCORES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def pct(count: int, total: int) -> float:
    """Return percentage with one decimal place."""
    if total == 0:
        return 0.0
    return round((count / total) * 100, 1)


def count_present(occupations: list[dict], field: str) -> int:
    """Count non-null values for a field."""
    return sum(1 for occ in occupations if occ.get(field) is not None)


def count_true(occupations: list[dict], field: str) -> int:
    """Count truthy boolean source flags."""
    return sum(1 for occ in occupations if occ.get(field) is True)


def merge_scores(occupations: list[dict], scores: dict) -> list[dict]:
    """Merge score data into occupation records, preserving rationales."""
    for occ in occupations:
        occ_id = occ["id"]
        occ_scores = {}
        occ_score_details = {}
        if occ_id in scores:
            for dim, data in scores[occ_id].items():
                if isinstance(data, dict) and "score" in data:
                    occ_scores[dim] = data["score"]
                    occ_score_details[dim] = {
                        "score": data.get("score"),
                        "rationale": data.get("rationale"),
                    }
                else:
                    occ_scores[dim] = data
                    occ_score_details[dim] = {
                        "score": data,
                        "rationale": None,
                    }
        occ["scores"] = occ_scores
        occ["score_details"] = occ_score_details
    return occupations


def extract_score_details(occupations: list[dict]) -> dict[str, dict]:
    """Detach score rationales that are only needed after a user selects a card."""
    details_by_occupation = {}
    for occupation in occupations:
        details = occupation.pop("score_details", {})
        if details:
            details_by_occupation[occupation["id"]] = details
    return details_by_occupation


def compute_upskill_paths(occupations: list[dict]) -> list[dict]:
    """Derive top 5 upskill paths per occupation (same sector, ranked by h2_adjacency + transition_demand)."""
    by_sector = {}
    for occ in occupations:
        s = occ.get("sector", "Unknown")
        by_sector.setdefault(s, []).append(occ)

    for occ in occupations:
        sector = occ.get("sector", "Unknown")
        candidates = by_sector.get(sector, [])
        scored = []
        for c in candidates:
            if c["id"] == occ["id"]:
                continue
            h2 = c.get("scores", {}).get("h2_adjacency")
            td = c.get("scores", {}).get("transition_demand")
            if h2 is not None and td is not None:
                scored.append((c["id"], h2 + td))
        scored.sort(key=lambda x: -x[1])
        occ["upskill_paths"] = [s[0] for s in scored[:5]]

    return occupations


def compute_workforce_gap(occupations: list[dict]) -> int | None:
    """Compute indicative workforce gap from PLFS subdivision-allocated supply."""
    eligible = [
        occ for occ in occupations
        if occ.get("scores", {}).get("h2_adjacency") is not None
        and occ["scores"]["h2_adjacency"] >= H2_ADJACENCY_THRESHOLD
    ]

    if not eligible:
        return None

    if any(occ.get("supply_estimate") is None for occ in eligible):
        return None

    h2_workforce = sum((occ.get("supply_estimate") or 0) for occ in eligible)
    gap = (NGHM_TARGET_MMT * LABOUR_INTENSITY) - h2_workforce
    return max(0, gap)


def compute_summary_metrics(occupations: list[dict]) -> dict:
    """Compute 3 headline metrics for summary bar."""
    h2_ready = 0
    fast_upskill = 0
    for occ in occupations:
        scores = occ.get("scores", {})
        h2 = scores.get("h2_adjacency")
        td = scores.get("transition_demand")
        st = scores.get("skill_transferability")

        if h2 is not None and h2 >= H2_ADJACENCY_THRESHOLD:
            h2_ready += 1
        if st is not None and td is not None and st >= 7.0 and td >= 7.0:
            fast_upskill += 1

    workforce_gap = compute_workforce_gap(occupations)
    return {
        "h2_ready_occupations": h2_ready,
        "workforce_gap_2030": workforce_gap,
        "workforce_gap_supported": workforce_gap is not None,
        "fast_upskill_paths": fast_upskill,
    }


def compute_data_quality(occupations: list[dict]) -> dict:
    """Compute data coverage and source status for the current dataset view."""
    total = len(occupations)
    coverage = {}
    for field in ["employment", "median_wage_inr", "formal_sector_pct"]:
        count = count_present(occupations, field)
        coverage[field] = {
            "count": count,
            "total": total,
            "pct": pct(count, total),
        }

    source_counts = {}
    for source_key, source_name in [
        ("source_ncs", "ncs"),
        ("source_plfs", "plfs"),
        ("source_ncvet", "ncvet"),
    ]:
        count = count_true(occupations, source_key)
        source_counts[source_name] = {
            "count": count,
            "total": total,
            "pct": pct(count, total),
        }

    labour_market_fields = [coverage[field]["count"] for field in ["employment", "median_wage_inr", "formal_sector_pct"]]
    if all(count == 0 for count in labour_market_fields):
        labour_market_status = "pending"
    elif all(count == total for count in labour_market_fields):
        labour_market_status = "complete"
    else:
        labour_market_status = "partial"

    h2_ready = [
        occ for occ in occupations
        if occ.get("scores", {}).get("h2_adjacency") is not None
        and occ["scores"]["h2_adjacency"] >= H2_ADJACENCY_THRESHOLD
    ]
    h2_ready_employment_count = count_present(h2_ready, "employment")
    h2_ready_supply_count = count_present(h2_ready, "supply_estimate")
    workforce_gap_supported = compute_workforce_gap(occupations) is not None

    notes = []
    if labour_market_status != "complete":
        notes.append("Current build is a scored occupation atlas; labour-market joins are still incomplete.")
    if not workforce_gap_supported:
        notes.append("Workforce gap by 2030 is hidden until H2-ready occupations have PLFS subdivision supply coverage.")
    else:
        notes.append("Workforce gap uses PLFS subdivision-allocated supply estimates; indicative, not occupation-observed.")

    return {
        "labour_market_status": labour_market_status,
        "workforce_gap_supported": workforce_gap_supported,
        "coverage": coverage,
        "source_counts": source_counts,
        "h2_ready_employment_coverage": {
            "count": h2_ready_employment_count,
            "total": len(h2_ready),
            "pct": pct(h2_ready_employment_count, len(h2_ready)),
        },
        "h2_ready_supply_coverage": {
            "count": h2_ready_supply_count,
            "total": len(h2_ready),
            "pct": pct(h2_ready_supply_count, len(h2_ready)),
        },
        "notes": notes,
    }


def write_h2_csv(occupations: list[dict]):
    """Write filtered CSV of H2-ready occupations."""
    h2_occs = [
        occ for occ in occupations
        if occ.get("scores", {}).get("h2_adjacency") is not None
        and occ["scores"]["h2_adjacency"] >= H2_ADJACENCY_THRESHOLD
    ]

    fields = ["id", "slug", "title", "sector", "nco_code", "employment",
              "median_wage_inr", "education_req", "formal_sector_pct",
              "supply_estimate", "supply_source", "supply_nco_subdivision",
              "supply_sample_count",
              "h2_adjacency", "transition_demand", "skill_transferability",
              "digital_automation_exposure", "formalization_rate", "scarcity_risk"]

    with open(OUTPUT_CSV_H2, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=fields,
            extrasaction="ignore",
            lineterminator="\n",
        )
        writer.writeheader()
        for occ in h2_occs:
            row = {k: occ.get(k) for k in fields[:13]}
            for dim in fields[13:]:
                row[dim] = occ.get("scores", {}).get(dim)
            writer.writerow({key: sanitize_csv_value(value) for key, value in row.items()})

    print(f"H2-ready CSV: {len(h2_occs)} occupations -> {OUTPUT_CSV_H2}")


ASSUMPTIONS_CSV_FIELDS = [
    "component", "item_id", "item_label", "parameter", "value", "unit",
    "phase", "source", "source_type", "confidence", "notes",
]

# Archetype top-level fields the demand math actually divides/multiplies by.
# h2_input_mt_per_unit and construction_years are not in the original plan's
# enumerated list but model/compute.py and model/timeline.py both use them;
# they carry the same "described in the archetype's own text" source semantics
# as h2_output_mt_per_year and capacity_mw, so they get the same treatment.
ARCHETYPE_TOP_LEVEL_FIELDS = [
    ("h2_output_mt_per_year", "MT H2/year"),
    ("capacity_mw", "MW"),
    ("h2_input_mt_per_unit", "MT H2/unit/year"),
    ("construction_years", "years"),
]

PATHWAY_FIELDS = [
    ("reskill_months", "months"),
    ("reskill_cost_inr", "INR"),
    ("skill_overlap", "fraction"),
]

# scenario.production/downstream/upstream link fields: also not in the
# original plan list, but compute_multi_archetype_demand() uses them and
# their basis is stated in the scenario's own description (e.g. "50%
# conversion to ammonia"), so source_type is modeled_choice -- the prose is
# restated in notes, never promoted into source as if it were a citation.
SCENARIO_LINK_FIELDS = {
    "production": ("share", "fraction"),
    "downstream": ("conversion_share", "fraction"),
    "upstream": ("re_ratio_gw_per_gw_electrolyser", "GW RE/GW electrolyser"),
}


def write_assumptions_register(output_dir: str) -> str:
    """Emit assumptions-register.csv: every coefficient the model uses, with its source.

    One row per number the demand/timeline/pathway math actually reads from
    model/archetypes.json, model/clusters.json, model/pathways.json, and
    model/scenarios.json. Sorted by (component, item_id, parameter, phase)
    for determinism; phase is included in the sort/uniqueness key because
    the same (archetype, nco_group) pair carries separate construction/
    commissioning/operations coefficient rows.
    """
    archetypes = load_archetypes()
    clusters_data = load_clusters()
    pathways_data = load_pathways()
    scenarios = load_scenarios()

    archetype_names = {a.get("id", ""): a.get("name", a.get("id", "")) for a in archetypes}
    rows = []

    for arch in archetypes:
        arch_id = arch.get("id", "")
        arch_name = archetype_names.get(arch_id, arch_id)
        notes = arch.get("description", "")
        caveats = arch.get("caveats", "")
        if caveats:
            notes = f"{notes} Caveats: {caveats}" if notes else caveats
        for field, unit in ARCHETYPE_TOP_LEVEL_FIELDS:
            if arch.get(field) is None:
                continue
            rows.append({
                "component": "archetype", "item_id": arch_id, "item_label": arch_name,
                "parameter": field, "value": arch[field], "unit": unit, "phase": "",
                "source": "", "source_type": "archetype_specification",
                "confidence": "", "notes": notes,
            })

        for coeff in arch.get("coefficients", []):
            rows.append({
                "component": "staffing_coefficient",
                "item_id": f"{arch_id}:{coeff['nco_group']}",
                "item_label": f"{arch_name}: {coeff.get('nco_group_title', coeff['nco_group'])}",
                "parameter": "headcount_per_unit", "value": coeff["headcount_per_unit"],
                "unit": "workers/unit", "phase": coeff.get("phase", ""),
                "source": coeff.get("source", ""), "source_type": coeff.get("source_type", ""),
                "confidence": "", "notes": coeff.get("notes", ""),
            })

    for cluster in clusters_data.get("clusters", []):
        cluster_id = cluster.get("id", "")
        cluster_name = cluster.get("name", cluster_id)
        affinity = cluster.get("archetype_affinity", {})
        for arch_id, arch_name in archetype_names.items():
            if arch_id not in affinity:
                continue
            rows.append({
                "component": "cluster_affinity", "item_id": f"{cluster_id}:{arch_id}",
                "item_label": f"{cluster_name} -> {arch_name}", "parameter": "affinity_share",
                "value": affinity[arch_id], "unit": "fraction", "phase": "",
                "source": "internal HyGOAT modeling", "source_type": "modeled_choice",
                "confidence": "", "notes": "",
            })

    for pathway in pathways_data.get("pathways", []):
        item_id = f"{pathway['source_nco']}->{pathway['target_nco']}"
        item_label = f"{pathway.get('source_title', '')} -> {pathway.get('target_title', '')}"
        bridging = ", ".join(pathway.get("bridging_skills", []))
        notes = f"Training: {pathway.get('training_type', '')} via {pathway.get('training_provider', '')}. Bridging skills: {bridging}"
        for field, unit in PATHWAY_FIELDS:
            rows.append({
                "component": "pathway", "item_id": item_id, "item_label": item_label,
                "parameter": field, "value": pathway[field], "unit": unit, "phase": "",
                "source": pathway.get("source", ""), "source_type": pathway.get("source_type", ""),
                "confidence": pathway.get("confidence", ""), "notes": notes,
            })

    for scenario in scenarios:
        scenario_id = scenario.get("id", "")
        scenario_name = scenario.get("name", scenario_id)
        scenario_desc = scenario.get("description", "")
        rows.append({
            "component": "scenario", "item_id": scenario_id, "item_label": scenario_name,
            "parameter": "target_mt", "value": scenario.get("target_mt"),
            "unit": "MT H2/year", "phase": "",
            "source": scenario_desc, "source_type": "policy_target",
            "confidence": "", "notes": "",
        })
        for link_key, (field, unit) in SCENARIO_LINK_FIELDS.items():
            for link in scenario.get(link_key, []):
                arch_id = link.get("archetype_id", "")
                if field not in link:
                    continue
                rows.append({
                    "component": "scenario_composition", "item_id": f"{scenario_id}:{arch_id}",
                    "item_label": f"{scenario_name} -> {archetype_names.get(arch_id, arch_id)}",
                    "parameter": field, "value": link[field], "unit": unit, "phase": "",
                    "source": "internal HyGOAT modeling (scenario composition choice)",
                    "source_type": "modeled_choice", "confidence": "", "notes": scenario_desc,
                })

    rows.sort(key=lambda r: (r["component"], r["item_id"], r["parameter"], r["phase"]))

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "assumptions-register.csv")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=ASSUMPTIONS_CSV_FIELDS, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: sanitize_csv_value(row.get(key, "")) for key in ASSUMPTIONS_CSV_FIELDS})

    print(f"Assumptions register: {len(rows)} rows -> {output_path}")
    return output_path


def inject_base_url(base_url: str):
    """Generate web/dev and docs/public JS assets from template with BASE_URL injected."""
    if not os.path.exists(TEMPLATE_FILE):
        print(f"WARN: Template not found at {TEMPLATE_FILE}, skipping JS generation")
        return
    with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
        template = f.read()
    os.makedirs(WEB_DIR, exist_ok=True)
    os.makedirs(DOCS_DIR, exist_ok=True)

    web_js = template.replace("__BASE_URL__", "")
    web_output_js = os.path.join(WEB_DIR, "main.js")
    with open(web_output_js, "w", encoding="utf-8") as f:
        f.write(web_js)
    print(f"Generated: {web_output_js} (base_url='')")

    docs_js = template.replace("__BASE_URL__", base_url)
    docs_output_js = os.path.join(DOCS_DIR, "main.js")
    with open(docs_output_js, "w", encoding="utf-8") as f:
        f.write(docs_js)
    print(f"Generated: {docs_output_js} (base_url={base_url!r})")


def sync_model_data():
    """Copy model JSON files to docs/ and web/ for frontend access."""
    os.makedirs(DOCS_DIR, exist_ok=True)
    os.makedirs(WEB_DIR, exist_ok=True)
    for filename in MODEL_JSON_FILES:
        source = os.path.join(MODEL_DIR, filename)
        if not os.path.exists(source):
            print(f"WARN: Model file not found: {source}")
            continue
        for target_dir in [DOCS_DIR, WEB_DIR]:
            target = os.path.join(target_dir, filename)
            shutil.copy2(source, target)
            print(f"Copied model data: {target}")


def load_chunks():
    """Load shared HTML chunks from web/_chunks/ into a dict of {name: content}."""
    chunks = {}
    if not os.path.isdir(CHUNKS_DIR):
        return chunks
    for filename in os.listdir(CHUNKS_DIR):
        if filename.endswith(".html"):
            chunk_name = filename.rsplit(".", 1)[0]
            chunk_path = os.path.join(CHUNKS_DIR, filename)
            with open(chunk_path, "r", encoding="utf-8") as f:
                chunks[chunk_name] = f.read()
            print(f"Loaded chunk: {chunk_name}")
    return chunks


def resolve_page_template(page_path, output_path, chunks, page_vars):
    """Resolve <!-- #include X --> and {{var}} placeholders in an HTML page template.

    Each include marker references a key in *chunks.  Variables in the chunk
    content are resolved first, then the resolved chunk replaces the include
    marker.  Any remaining {{var}} markers in the page are resolved afterwards.
    """
    with open(page_path, "r", encoding="utf-8") as f:
        content = f.read()

    for chunk_name, chunk_content in sorted(chunks.items(), key=lambda x: -len(x[0])):
        marker = f"<!-- #include {chunk_name} -->"
        if marker not in content:
            continue
        resolved = chunk_content
        for var_name, var_value in page_vars.items():
            resolved = resolved.replace(f"{{{{{var_name}}}}}", var_value)
        content = content.replace(marker, resolved)

    for var_name, var_value in page_vars.items():
        content = content.replace(f"{{{{{var_name}}}}}", var_value)

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Resolved template -> {output_path}")


def resolve_all_pages(chunks):
    """Resolve every page in PAGE_VARS from its web/ template to docs/."""
    for page_rel, page_vars in PAGE_VARS.items():
        builder = PAGE_VAR_BUILDERS.get(page_rel)
        if builder:
            page_vars = {**page_vars, **builder()}
        source = os.path.join(WEB_DIR, page_rel)
        target = os.path.join(DOCS_DIR, page_rel)
        if not os.path.exists(source):
            print(f"WARN: page template missing: {source}")
            continue
        resolve_page_template(source, target, chunks, page_vars)


def sync_public_artifacts():
    """Mirror source shell/assets into docs/ and docs data into ignored web/ dev copies.

    web/ is canonical for all page templates.  Templates are resolved through
    resolve_all_pages() (chunk includes + variable substitution) before landing
    in docs/.  No Jinja2 — all template expansion is plain str.replace()."""
    os.makedirs(WEB_DIR, exist_ok=True)
    os.makedirs(DOCS_DIR, exist_ok=True)

    # Load shared chunks and resolve page templates from web/ -> docs/
    chunks = load_chunks()
    if chunks:
        resolve_all_pages(chunks)

    # Copy static (non-template) assets verbatim
    for filename in STATIC_PUBLIC_FILES:
        source_path = os.path.join(WEB_DIR, filename)
        output_path = os.path.join(DOCS_DIR, filename)
        if os.path.exists(source_path):
            parent = os.path.dirname(output_path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            shutil.copy2(source_path, output_path)
            print(f"Copied static asset: {output_path}")

    for source_rel, target_rel in RESEARCH_PUBLIC_FILES:
        source_path = os.path.join(PROJECT_ROOT, source_rel)
        output_path = os.path.join(DOCS_DIR, target_rel)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        shutil.copyfile(source_path, output_path)
        print(f"Copied research file: {output_path}")

    for docs_artifact in [OUTPUT_JSON, OUTPUT_JSON_ALL, OUTPUT_SCORE_DETAILS, OUTPUT_CSV_H2]:
        web_output = os.path.join(WEB_DIR, os.path.basename(docs_artifact))
        shutil.copy2(docs_artifact, web_output)
        print(f"Copied dev data: {web_output}")


def main():
    parser = argparse.ArgumentParser(description="Build occupations.json and web assets")
    parser.add_argument("--base-url", type=str, default="", help="Base URL for asset paths")
    args = parser.parse_args()

    # Load data
    occupations = load_occupations()
    scores = load_scores()
    print(f"Loaded {len(occupations)} occupations, {len(scores)} scored")

    # Merge scores
    occupations = merge_scores(occupations, scores)

    # Validate Phase 3 model sidecars
    validate_cluster_affinities(load_clusters(), load_archetypes())
    validate_pathways(load_pathways(), occupations)

    # Merge PLFS supply data (if available)
    supply_data = load_supply()
    occupations = allocate_supply(supply_data, occupations)
    if supply_data:
        supply_count = sum(1 for occ in occupations if occ.get("supply_estimate") is not None)
        print(f"PLFS supply merged: {supply_count} occupations with supply estimates")
    else:
        print("No PLFS supply data found (model/plfs_supply.json) — supply fields set to null")

    # Compute derived fields
    occupations = compute_upskill_paths(occupations)
    metrics = compute_summary_metrics(occupations)
    data_quality = compute_data_quality(occupations)

    # Count scored
    scored_count = sum(1 for occ in occupations if occ.get("scores"))

    # Filter to H2-relevant sectors
    h2_occupations = [
        occ for occ in occupations
        if occ.get("sector", "") in H2_SECTORS
    ]
    h2_metrics = compute_summary_metrics(h2_occupations)
    h2_data_quality = compute_data_quality(h2_occupations)
    h2_scored = sum(1 for occ in h2_occupations if occ.get("scores"))
    score_details = extract_score_details(occupations)

    # Build filtered output JSON (default view)
    output = {
        "dataset_version": DATASET_VERSION,
        "last_updated": DATASET_UPDATED,
        "total_occupations": len(h2_occupations),
        "total_all_occupations": len(occupations),
        "total_sectors": len(set(occ.get("sector", "Other") for occ in h2_occupations)),
        "total_all_sectors": len(set(occ.get("sector", "Other") for occ in occupations)),
        "scored_occupations": h2_scored,
        "summary": h2_metrics,
        "data_quality": h2_data_quality,
        "occupations": h2_occupations,
    }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"Written: {OUTPUT_JSON} ({len(h2_occupations)} H2-relevant occupations)")

    # Build full output JSON (for "Show All" toggle)
    output_all = {
        "dataset_version": DATASET_VERSION,
        "last_updated": DATASET_UPDATED,
        "total_occupations": len(occupations),
        "total_all_occupations": len(occupations),
        "total_sectors": len(set(occ.get("sector", "Other") for occ in occupations)),
        "total_all_sectors": len(set(occ.get("sector", "Other") for occ in occupations)),
        "scored_occupations": scored_count,
        "summary": metrics,
        "data_quality": data_quality,
        "occupations": occupations,
    }

    with open(OUTPUT_JSON_ALL, "w", encoding="utf-8") as f:
        json.dump(output_all, f, indent=2, ensure_ascii=False)
    print(f"Written: {OUTPUT_JSON_ALL} ({len(occupations)} all occupations)")

    with open(OUTPUT_SCORE_DETAILS, "w", encoding="utf-8") as f:
        json.dump(score_details, f, indent=2, ensure_ascii=False)
    print(f"Written: {OUTPUT_SCORE_DETAILS} ({len(score_details)} score-detail records)")

    # Summary
    print(f"\nSummary metrics:")
    print(f"  H2-Ready Occupations: {metrics['h2_ready_occupations']}")
    if metrics["workforce_gap_2030"] is None:
        print("  Workforce Gap by 2030: N/A (PLFS subdivision supply incomplete)")
    else:
        print(f"  Workforce Gap by 2030: {metrics['workforce_gap_2030']:,}")
    print(f"  Fast Upskill Paths: {metrics['fast_upskill_paths']}")

    # Write H2 CSV
    write_h2_csv(occupations)

    # Write assumptions register (every model coefficient + its source)
    write_assumptions_register(DOCS_DIR)

    # Generate JS
    inject_base_url(args.base_url)

    # Sync static shell/assets and ignored dev data copies
    sync_public_artifacts()

    # Copy model JSON files to docs/ and web/
    sync_model_data()


if __name__ == "__main__":
    main()
