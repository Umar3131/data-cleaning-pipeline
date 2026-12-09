import json

import pytest

from src.report_generator import generate_report


@pytest.fixture
def report():
    return {
        "input_rows": 100,
        "accepted_rows": 95,
        "rejected_rows": 5,
        "rule_violations": {
            "missing_InvoiceNo": 5
        },
        "warnings": {
            "negative_quantity": 10
        }
    }


def test_report_created(tmp_path, report):
    path = generate_report(report, tmp_path)

    assert path.is_file()


def test_report_metrics(tmp_path, report):
    path = generate_report(report, tmp_path)

    with path.open("r", encoding="utf-8") as file:
        result = json.load(file)

    assert result["input_rows"] == 100
    assert result["accepted_rows"] == 95
    assert result["rejected_rows"] == 5
    assert result["acceptance_rate_percent"] == 95.0
    assert result["rejection_rate_percent"] == 5.0
    assert result["row_reconciliation_passed"] is True
    assert "generated_at" in result


def test_invalid_reconciliation(tmp_path, report):
    report["accepted_rows"] = 90

    with pytest.raises(
        ValueError,
        match="Row reconciliation failed"
    ):
        generate_report(report, tmp_path)


def test_zero_input_rows(tmp_path):
    report = {
        "input_rows": 0,
        "accepted_rows": 0,
        "rejected_rows": 0
    }

    path = generate_report(report, tmp_path)

    with path.open("r", encoding="utf-8") as file:
        result = json.load(file)

    assert result["acceptance_rate_percent"] == 0.0
    assert result["rejection_rate_percent"] == 0.0