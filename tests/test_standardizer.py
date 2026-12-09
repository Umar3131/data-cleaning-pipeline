import pandas as pd
import pytest

from src.standardizer import standardize_data


@pytest.fixture
def config():
    return {
        "schema": {
            "numeric_columns": ["Quantity", "UnitPrice"],
            "datetime_columns": ["InvoiceDate"],
            "string_columns": ["CustomerID", "Country"]
        },
        "cleaning": {
            "trim_whitespace": True
        }
    }


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Quantity": ["5", "invalid"],
        "UnitPrice": ["12.50", "20.00"],
        "InvoiceDate": ["2011-01-01", "invalid"],
        "CustomerID": [17850.0, None],
        "Country": [" Pakistan ", "   "]
    })


def test_numeric_conversion(sample_data, config):
    result = standardize_data(sample_data, config)

    assert result["Quantity"].iloc[0] == 5
    assert pd.isna(result["Quantity"].iloc[1])
    assert result["UnitPrice"].iloc[0] == 12.5


def test_datetime_conversion(sample_data, config):
    result = standardize_data(sample_data, config)

    assert result["InvoiceDate"].iloc[0] == pd.Timestamp(
        "2011-01-01"
    )
    assert pd.isna(result["InvoiceDate"].iloc[1])


def test_string_standardization(sample_data, config):
    result = standardize_data(sample_data, config)

    assert result["Country"].iloc[0] == "Pakistan"
    assert pd.isna(result["Country"].iloc[1])


def test_customer_id_standardization(sample_data, config):
    result = standardize_data(sample_data, config)

    assert result["CustomerID"].iloc[0] == "17850"
    assert pd.isna(result["CustomerID"].iloc[1])


def test_original_data_unchanged(sample_data, config):
    original = sample_data.copy(deep=True)

    standardize_data(sample_data, config)

    pd.testing.assert_frame_equal(sample_data, original)


def test_whitespace_trimming_disabled(sample_data, config):
    config["cleaning"]["trim_whitespace"] = False

    result = standardize_data(sample_data, config)

    assert result["Country"].iloc[0] == " Pakistan "