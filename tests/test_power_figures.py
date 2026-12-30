"""Tests for the power calculation, Figure 1/2 generation, and Figure 2 provenance.

Figure 2's bars are a hard-coded manuscript aggregate. These tests pin the
coverage facts the README states and make sure the script keeps warning about
them instead of silently presenting the aggregate as derived from committed
data.
"""

import csv
from pathlib import Path

import numpy as np
import pytest

import make_figs as M

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "n1,n2,expected",
    [(10, 10, 1.32), (14, 16, 1.06), (17, 17, 0.99), (35, 35, 0.68)],
)
def test_detectable_d_matches_manuscript_table_4(n1, n2, expected):
    assert round(M.detectable_d(n1, n2), 2) == expected


def test_two_sided_power_at_zero_effect_equals_alpha():
    assert M.power_two_sample(0.0, 14, 16, alpha=0.05, two_sided=True) == pytest.approx(
        0.05, abs=1e-9
    )
    assert M.power_two_sample(0.0, 14, 16, alpha=0.05, two_sided=False) == pytest.approx(
        0.05, abs=1e-9
    )


def test_power_is_monotone_in_effect_size_and_sample_size():
    powers = [M.power_two_sample(d, 14, 16) for d in (0.2, 0.5, 0.8, 1.2)]
    assert all(b > a for a, b in zip(powers, powers[1:]))
    assert M.power_two_sample(0.5, 35, 35) > M.power_two_sample(0.5, 10, 10)


def test_detectable_d_decreases_with_sample_size():
    values = [M.detectable_d(n, n) for n in (10, 14, 17, 35, 60)]
    assert all(b < a for a, b in zip(values, values[1:]))


def test_figure1_is_generated_in_a_temporary_directory(tmp_path):
    M.make_figure1(str(tmp_path))
    for name in ("fig1_power.pdf", "fig1_power.png"):
        path = tmp_path / name
        assert path.exists() and path.stat().st_size > 0


def test_figure2_is_generated_and_warns_about_the_hard_coded_aggregate(tmp_path, capsys):
    M.make_figure2(str(tmp_path))
    out = capsys.readouterr().out
    assert "hard-coded" in out
    assert "data/citation_coding.csv" in out
    assert "4 usable" in out
    assert "at least 5 of 10 aggregate sources" in out
    for name in ("fig2_citation.pdf", "fig2_citation.png"):
        path = tmp_path / name
        assert path.exists() and path.stat().st_size > 0


def test_figure2_aggregate_is_internally_consistent():
    assert sum(value for _, value in M.FIG2_PATTERNS) == M.FIG2_SOURCES_TOTAL
    assert M.FIG2_SOURCES_TOTAL == 10
    for _, numerator, denominator in M.FIG2_FEATURES:
        assert 0 <= numerator <= denominator
    # Panel (b) uses the manuscript's feature denominators, not the 10-source
    # comparison-group denominator.
    assert {d for _, _, d in M.FIG2_FEATURES} == {15, 11, 10}


def test_citation_coding_coverage_matches_the_readme_facts():
    coverage = M.citation_coding_coverage()
    assert coverage["rows"] == 6
    assert coverage["usable"] == 4
    assert len(coverage["usable_citing_sources"]) == 3
    assert coverage["citing_rows_in_sheet"] == 5
    assert coverage["aggregate_sources"] == 10
    assert coverage["aggregate_sources_missing"] == 5
    counts = coverage["comparison_group_counts"]
    assert counts == {"own study": 1, "once then dropped": 1, "omitted": 2}


def test_committed_coding_sheet_really_has_six_rows():
    with open(ROOT / "data" / "citation_coding.csv", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 6
    assert sum("not retrievable" in (r["coded_sentence"] or "").lower() for r in rows) == 2


def test_readme_describes_figure2_as_a_manuscript_aggregate():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "hard-coded transcription of the manuscript's aggregate" in readme
    assert "not a computation from `data/citation_coding.csv`" in readme
    assert "at least five of the ten sources" in readme
