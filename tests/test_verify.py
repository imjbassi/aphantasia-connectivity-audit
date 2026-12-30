"""Tests for verify.py's token screening and its 10-key scope."""

import csv
from pathlib import Path

import pytest

import verify as V

ROOT = Path(__file__).resolve().parents[1]

# Ten extraction studies that have no token checks in scripts/verify.py.
UNCOVERED_STUDIES = {
    "zeman2010", "fulford2018", "wicken2021", "keogh2024", "montabes2024",
    "tian2025", "chang2025", "takamura2026", "wuyu2026", "noble2026",
}


def _study_keys():
    with open(ROOT / "data" / "extraction_studies.csv", encoding="utf-8", newline="") as handle:
        return {row["study_key"] for row in csv.DictReader(handle)}


def test_checks_cover_nine_of_nineteen_extraction_studies_plus_jin_review():
    studies = _study_keys()
    assert len(studies) == 19
    covered = set(V.CHECKS) & studies
    assert len(V.CHECKS) == 10
    assert len(covered) == 9
    assert "jin2024" in V.CHECKS and "jin2024" not in studies
    assert studies - covered == UNCOVERED_STUDIES


def test_evaluate_study_passes_only_when_all_tokens_are_found():
    rows = V.evaluate_study(
        "VVIQ scores ranged from 16 to 23; p = 0.008.",
        [("VVIQ 16-23", ["16", "23"]), ("p=.008", ["0.008"]), ("missing", ["999"])],
    )
    assert [r["ok"] for r in rows] == [True, True, False]
    assert rows[0]["hits"] == ["16", "23"]
    assert rows[2]["hits"] == []


def test_evaluate_study_is_case_insensitive_and_returns_all_rows():
    rows = V.evaluate_study(
        "EXTEND biobank, NO REGION differed, p<0.001 FDR",
        [("EXTEND", ["extend"]), ("no region", ["no region"]), ("FDR", ["fdr", "0.001"])],
    )
    assert all(r["ok"] for r in rows)
    assert len(rows) == 3


def test_text_loads_and_strips_xml(tmp_path):
    pdf_dir = tmp_path / "pdfs"
    pdf_dir.mkdir()
    (pdf_dir / "toy.xml").write_text(
        "<article><p>VVIQ 16 and 23</p><p>p = 0.008</p></article>", encoding="utf-8"
    )
    loaded = V.text("toy", pdf_dir)
    assert "VVIQ 16 and 23" in loaded
    assert "<p>" not in loaded
    assert "  " not in loaded
    rows = V.evaluate_study(loaded, [("tokens", ["16", "23", "0.008"])])
    assert rows[0]["ok"]


def test_main_reports_scope_and_missing_sources(tmp_path, capsys):
    pdf_dir = tmp_path / "pdfs"
    pdf_dir.mkdir()
    exit_code = V.main(["--pdf-dir", str(pdf_dir)])
    out = capsys.readouterr().out
    assert exit_code == 0
    assert "Token screening for 10 source keys" in out
    assert "cannot load" in out
    for key in ("milton2021", "liu2025", "jin2024"):
        assert f"=== {key} ===" in out
