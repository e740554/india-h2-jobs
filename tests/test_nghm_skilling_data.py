"""Arithmetic and source-link checks for research/nghm-skilling/states.csv.

The figures come from Lok Sabha AU 478 Table 3 (trained and certified) and
Lok Sabha AU 2849 (SIGHT awards). These tests re-run the published additions
and the people-per-1,000-TPA ratios so the research table cannot drift.
"""

import csv
import os

PROJECT_ROOT = os.path.join(os.path.dirname(__file__), "..")
RESEARCH_DIR = os.path.join(PROJECT_ROOT, "research", "nghm-skilling")
STATES_CSV = os.path.join(RESEARCH_DIR, "states.csv")

STATES = [
    "Rajasthan",
    "Maharashtra",
    "Gujarat",
    "Tamil Nadu",
    "Andhra Pradesh",
    "Telangana",
    "Odisha",
]
# National totals published in LS AU 478 Table 3 (14 States/UTs).
NATIONAL_TRAINED = 8149
NATIONAL_CERTIFIED = 7248


def _rows():
    with open(STATES_CSV, encoding="utf-8", newline="") as f:
        return {row["state"]: row for row in csv.DictReader(f)}


def _int(value):
    return int(value) if value.strip() else None


def test_states_csv_has_the_seven_states():
    assert list(_rows()) == STATES


def test_female_plus_male_equals_published_totals():
    for state, row in _rows().items():
        if row["au478_in_nghm_table"] != "yes":
            continue
        for metric in ("trained", "certified"):
            total = _int(row[f"au478_{metric}"])
            female = _int(row[f"au478_{metric}_female"])
            male = _int(row[f"au478_{metric}_male"])
            assert female + male == total, f"{state} {metric}"


def test_telangana_has_no_nghm_table_count():
    row = _rows()["Telangana"]
    assert row["au478_in_nghm_table"] == "no"
    # AU 478 Table 3 publishes no Telangana figure, so the cells are blank, not 0.
    assert row["au478_trained"] == "" and row["au478_certified"] == ""
    assert row["trained_per_1000_tpa"] == "" and row["certified_per_1000_tpa"] == ""


def test_six_table3_state_sums_and_national_shares():
    rows = [r for r in _rows().values() if r["au478_in_nghm_table"] == "yes"]
    assert len(rows) == 6
    trained = sum(_int(r["au478_trained"]) for r in rows)
    certified = sum(_int(r["au478_certified"]) for r in rows)
    assert (trained, certified) == (2923, 2555)
    assert round(100 * trained / NATIONAL_TRAINED, 2) == 35.87
    assert round(100 * certified / NATIONAL_CERTIFIED, 2) == 35.25


def test_uniquely_located_mode1_totals():
    rows = _rows()
    expected = {
        "Rajasthan": 0,
        "Maharashtra": 0,
        "Gujarat": 10000 + 90000 + 90000 + 49000,
        "Tamil Nadu": 90000 + 90000,
        "Andhra Pradesh": 90000,
        "Telangana": 0,
        "Odisha": 10500 + 90000 + 90000,
    }
    for state, tpa in expected.items():
        assert _int(rows[state]["sight_mode1_tpa_exclusive"]) == tpa, state
    assert sum(expected.values()) - expected["Telangana"] == 699500


def test_uniquely_located_electrolyser_total():
    rows = _rows()
    gujarat = (300 + 100 + 300 + 63 + 198.5) + (101.5 + 200 + 237 + 300 + 10 + 300)
    assert float(rows["Gujarat"]["electrolyser_mwpa_located"]) == gujarat == 2110.0
    six = sum(
        float(r["electrolyser_mwpa_located"])
        for r in rows.values()
        if r["au478_in_nghm_table"] == "yes"
    )
    assert six == 2511.5


def test_people_per_1000_tpa_ratios():
    for state, row in _rows().items():
        tpa = _int(row["sight_mode1_tpa_exclusive"])
        for metric in ("trained", "certified"):
            published = row[f"{metric}_per_1000_tpa"]
            if not tpa:
                assert published == "", f"{state}: ratio must be blank when TPA is zero"
                continue
            expected = round(_int(row[f"au478_{metric}"]) / (tpa / 1000), 4)
            assert float(published) == expected, f"{state} {metric}"


def test_every_row_cites_a_source_url():
    for state, row in _rows().items():
        assert "https://" in row["sources"], state
        assert "AU478_tpzCwV.pdf" in row["sources"], state
        assert "AU2849_PMEfUA.pdf" in row["sources"], state


def test_research_files_carry_no_private_paths_or_links():
    for name in ("dossier.md", "source-inventory.md", "states.csv", "README.md", "METHODOLOGY.md"):
        with open(os.path.join(RESEARCH_DIR, name), encoding="utf-8") as f:
            text = f.read()
        for marker in (
            "raw/",
            "t3.codes",
            "Mr.E",
            "sansad.in/ls/questions",
            "https://energy.rajasthan.gov.in/",
            "16895839291979220230717_dj_AP_GH2_GNH3_abstract.pdf",
        ):
            assert marker not in text, f"{name} contains {marker!r}"


def test_andhra_pradesh_policy_is_marked_superseded():
    row = _rows()["Andhra Pradesh"]
    assert "superseded" in row["policy_status"]
    assert "1.50 MTPA" in row["policy_gh2_target"]
    assert "2024ENY_33768_MS37.pdf" in row["sources"]
