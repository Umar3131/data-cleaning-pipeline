import pandas as pd
import pytest

from src.cleaner import clean_data
from src.config_loader import load_config


@pytest.fixture
def config():
    return load_config("config/cleaning_rules.yaml")


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "InvoiceNo": ["1001", "1002", "1003"],
        "StockCode": ["A", "B", "C"],
        "Description": ["Laptop", "Mouse", "Keyboard"],
        "Quantity": [5, -2, 10],
        "InvoiceDate": pd.to_datetime([
            "2011-01-01",
            "2011-01-02",
            "2011-01-03"
        ]),
        "UnitPrice": [100.0, 20.0, 30.0],
        "CustomerID": ["101", None, "103"],
        "Country": ["Pakistan", "Pakistan", "Pakistan"]
    })


def test_valid_records_retained(sample_data, config):
    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert len(cleaned) == 3
    assert rejected.empty
    assert report["accepted_rows"] == 3


def test_missing_required_value(sample_data, config):
    sample_data.loc[0, "InvoiceNo"] = None

    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert len(cleaned) == 2
    assert len(rejected) == 1
    assert "missing_InvoiceNo" in (
        rejected["rejection_reason"].iloc[0]
    )


def test_optional_missing_value_warning(sample_data, config):
    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert report["warnings"]["missing_CustomerID"] == 1
    assert len(cleaned) == 3


def test_negative_quantity_warning(sample_data, config):
    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert report["warnings"]["negative_quantity"] == 1
    assert len(cleaned) == 3


def test_duplicate_warning(sample_data, config):
    sample_data = pd.concat(
        [sample_data, sample_data.iloc[[0]]],
        ignore_index=True
    )

    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert report["warnings"]["duplicate_rows"] == 1
    assert len(cleaned) == 4


def test_extreme_quantity_warning(sample_data, config):
    sample_data.loc[0, "Quantity"] = 20000

    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert report["warnings"]["extreme_quantity"] == 1


def test_negative_price_warning(sample_data, config):
    sample_data.loc[0, "UnitPrice"] = -10.0

    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert report["warnings"]["negative_unit_price"] == 1


def test_configurable_rejection(sample_data, config):
    config["cleaning"]["quantity"]["negative"] = "reject"

    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert len(cleaned) == 2
    assert len(rejected) == 1
    assert report["rejected_rows"] == 1


def test_multiple_rejection_reasons(sample_data, config):
    sample_data.loc[0, "InvoiceNo"] = None
    sample_data.loc[0, "UnitPrice"] = None

    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    reason = rejected["rejection_reason"].iloc[0]

    assert "missing_InvoiceNo" in reason
    assert "missing_UnitPrice" in reason
    assert len(rejected) == 1


def test_row_reconciliation(sample_data, config):
    sample_data.loc[0, "InvoiceNo"] = None

    cleaned, rejected, report = clean_data(
        sample_data, config
    )

    assert len(cleaned) + len(rejected) == len(sample_data)
    assert report["input_rows"] == 3


def test_original_data_unchanged(sample_data, config):
    original = sample_data.copy(deep=True)

    clean_data(sample_data, config)

    pd.testing.assert_frame_equal(sample_data, original)