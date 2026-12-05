import pytest

from tabulint.checker import check_file


def test_detects_duplicate_headers_and_wrong_field_count(tmp_path):
    path = tmp_path / "sample.csv"
    path.write_text("id,name,name\n1,Ada,Blue\n2,Grace\n", encoding="utf-8")

    report = check_file(path)

    codes = [issue.code for issue in report.issues]
    assert "duplicate_header" in codes
    assert "field_count" in codes
    assert report.errors == 2


def test_detects_duplicate_rows(tmp_path):
    path = tmp_path / "sample.csv"
    path.write_text("id,name\n1,Ada\n1,Ada\n", encoding="utf-8")

    report = check_file(path)

    assert any(issue.code == "duplicate_row" for issue in report.issues)
    assert report.warnings == 1


def test_empty_file(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("", encoding="utf-8")

    report = check_file(path)

    assert report.errors == 1
    assert report.issues[0].code == "empty_file"


def test_rejects_multi_character_delimiter(tmp_path):
    path = tmp_path / "sample.csv"
    path.write_text("a,b\n1,2\n", encoding="utf-8")

    with pytest.raises(ValueError):
        check_file(path, delimiter="||")
