import json

import pandas as pd
import pytest

from main import run_pipeline


@pytest.fixture
def sample_file(tmp_path):
    data = pd.DataFrame({
        "InvoiceNo": ["1001", "1002", None],
        "StockCode": ["A", "B", "C"],
        "Description": ["Laptop", "Mouse", "Keyboard"],
        "Quantity": [5, -2, 10],
        "InvoiceDate": [
            "2011-01-01",
            "2011-01-02",
            "2011-01-03"
        ],
        "UnitPrice": [100.0, 20.0, 30.0],
        "CustomerID": ["101", None, "103"],
        "Country": ["Pakistan", "Pakistan", "Pakistan"]
    })

    path = tmp_path / "input.csv"

    data.to_csv(path, index=False)

    return path


def test_complete_pipeline(tmp_path, sample_file):
    result = run_pipeline(
        input_path=sample_file,
        output_dir=tmp_path / "processed",
        rejected_dir=tmp_path / "rejected",
        report_dir=tmp_path / "reports",
        log_dir=tmp_path / "logs"
    )

    assert result["report"]["input_rows"] == 3
    assert result["report"]["accepted_rows"] == 2
    assert result["report"]["rejected_rows"] == 1

    assert result["output_paths"]["cleaned"].is_file()
    assert result["output_paths"]["rejected"].is_file()
    assert result["report_path"].is_file()

    cleaned = pd.read_csv(
        result["output_paths"]["cleaned"]
    )

    rejected = pd.read_csv(
        result["output_paths"]["rejected"]
    )

    assert len(cleaned) == 2
    assert len(rejected) == 1

    assert "missing_InvoiceNo" in (
        rejected["rejection_reason"].iloc[0]
    )

    with result["report_path"].open(
        "r", encoding="utf-8"
    ) as file:
        report = json.load(file)

    assert report["row_reconciliation_passed"] is True

    assert (tmp_path / "logs" / "pipeline.log").is_file()


def test_pipeline_missing_input(tmp_path):
    with pytest.raises(FileNotFoundError):
        run_pipeline(
            input_path=tmp_path / "missing.csv",
            output_dir=tmp_path / "processed",
            rejected_dir=tmp_path / "rejected",
            report_dir=tmp_path / "reports",
            log_dir=tmp_path / "logs"
        )

    assert not (
        tmp_path / "processed" / "cleaned_data.csv"
    ).exists()


def test_pipeline_invalid_schema(tmp_path):
    path = tmp_path / "invalid.csv"

    pd.DataFrame({
        "Quantity": [5, 10]
    }).to_csv(path, index=False)

    with pytest.raises(
        ValueError,
        match="Missing required columns"
    ):
        run_pipeline(
            input_path=path,
            output_dir=tmp_path / "processed",
            rejected_dir=tmp_path / "rejected",
            report_dir=tmp_path / "reports",
            log_dir=tmp_path / "logs"
        )