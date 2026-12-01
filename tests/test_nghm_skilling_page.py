"""Checks for the published /nghm-skilling/ page and its research downloads."""

import csv
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from build.build import (
    DATASET_VERSION,
    PAGE_VARS,
    RESEARCH_PUBLIC_FILES,
    load_nghm_table3_states,
    nghm_skilling_page_vars,
    render_nghm_share_note,
    render_nghm_states_chart,
    render_nghm_states_table,
)

PROJECT_ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS_DIR = os.path.join(PROJECT_ROOT, "docs")
PAGE = os.path.join(DOCS_DIR, "nghm-skilling", "index.html")
STATES_CSV = os.path.join(PROJECT_ROOT, "research", "nghm-skilling", "states.csv")
AU478_URL = "https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU478_tpzCwV.pdf"
AU2849_URL = "https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU2849_PMEfUA.pdf"


def _page():
    with open(PAGE, encoding="utf-8") as f:
        return f.read()


def _read_normalized(path):
    with open(path, "rb") as f:
        return f.read().replace(b"\r\n", b"\n")


def test_page_is_registered_and_built():
    assert "nghm-skilling/index.html" in PAGE_VARS
    assert os.path.exists(PAGE)
    content = _page()
    assert "{{" not in content and "#include" not in content
    assert f"Dataset v{DATASET_VERSION}" in content
    assert '<link rel="stylesheet" href="../style.css' in content


def test_page_carries_the_disclosure_and_limits():
    content = _page()
    assert "HyGOAT-branded open-source project built by HyGOAT and Ekavikalp Pvt Ltd" in content
    assert "not a government forecast" in content
    assert "not a substitute for the Atlas demand or supply model" in content
    assert "not official trainee or placement counts" in content
    assert "is not a 2030 jobs or capacity outcome" in content
    assert "HHP Two Pvt Ltd award of 10,000 TPA" in content


def test_page_links_its_primary_sources():
    content = _page()
    assert AU478_URL in content
    assert AU2849_URL in content
    assert "https://sansad.in/ls/questions" not in content
    assert 'href="states.csv"' in content


def test_research_downloads_match_their_source():
    for source_rel, target_rel in RESEARCH_PUBLIC_FILES:
        source = os.path.join(PROJECT_ROOT, source_rel)
        target = os.path.join(DOCS_DIR, target_rel)
        assert os.path.exists(target), target
        assert _read_normalized(source) == _read_normalized(target), target_rel


def test_page_table_matches_states_csv():
    content = _page()
    with open(STATES_CSV, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        match = re.search(
            rf'<th scope="row">{re.escape(row["state"])}</th>'
            r'<td class="num">([^<]*)</td><td class="num">([^<]*)</td>',
            content,
        )
        if row["au478_in_nghm_table"] == "yes":
            assert match, row["state"]
            assert match.groups() == (row["au478_trained"], row["au478_certified"]), row["state"]
        else:
            assert match is None, f'{row["state"]} is not in AU 478 Table 3 and must not render'


def test_states_outside_table3_are_not_rendered():
    content = _page()
    assert "Telangana" not in content
    assert "states.png" not in content


def test_chart_is_generated_from_table3_rows():
    rows = load_nghm_table3_states()
    assert [r["state"] for r in rows] == [
        "Rajasthan", "Maharashtra", "Gujarat", "Tamil Nadu", "Andhra Pradesh", "Odisha",
    ]
    chart = render_nghm_states_chart(rows)
    assert chart in _page()
    assert chart.count('class="nghm-row"') == 6
    assert "--w:100.0%" in chart  # Gujarat sets both the people and the capacity scale
    for r in rows:
        assert f'{int(r["au478_trained"]):,} trained' in chart
        assert f'{int(r["au478_certified"]):,} certified' in chart
        assert f'{int(r["sight_mode1_tpa_exclusive"]):,} TPA' in chart


def test_table_and_share_note_are_generated_from_states_csv():
    rows = load_nghm_table3_states()
    content = _page()
    assert render_nghm_states_table(rows) in content
    assert render_nghm_share_note(rows) in content
    assert "35.87% of the national trained count and 35.25% of the certified count" in content
    assert '<th scope="row">6 States, total</th><td class="num">2,923</td><td class="num">2,555</td>' in content
    assert "699,500" in content and "2,511.5" in content
    assert set(nghm_skilling_page_vars()) == {"nghm_states_chart", "nghm_states_table", "nghm_share_note"}


def test_table_is_a_keyboard_reachable_scroll_region():
    content = _page()
    assert '<div class="table-scroll" tabindex="0" role="region" aria-label="State table">' in content


def test_methodology_states_the_audit_limits():
    with open(os.path.join(DOCS_DIR, "methodology", "index.html"), encoding="utf-8") as f:
        content = f.read()
    section = content[content.index('id="nghm-skilling-audit"'):]
    assert 'href="#nghm-skilling-audit"' in content
    assert 'href="../nghm-skilling/"' in section
    assert "HyGOAT-branded open-source project built by HyGOAT and Ekavikalp Pvt Ltd" in section
    assert "A 2026 trainee stock is not a 2030 jobs or capacity outcome" in section
    assert "excludes the HHP Two Pvt Ltd award of 10,000 TPA" in section
    assert AU2849_URL in section
    assert "Official certified series do not share one definition" in section
    assert "no official people-trained target for the Rs 35 crore scheme" in section
    assert "not official trainee or placement counts" in section


def test_page_links_to_the_methodology_limits():
    assert 'href="../methodology/#nghm-skilling-audit"' in _page()
