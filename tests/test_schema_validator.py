import pandas as pd
import pytest

from src.schema_validator import validate_schema


@pytest.fixture
def config():
    return {
        "schema": {
            "required_columns": [
                "InvoiceNo",
                "Quantity",
                "UnitPrice"
            ]
        }
    }


def test_valid_schema(config):
    data = pd.DataFrame({
        "InvoiceNo": ["1001", "1002"],
        "Quantity": [5, 10],
        "UnitPrice": [12.5, 20.0]
    })

    validate_schema(data, config)


def test_missing_required_column(config):
    data = pd.DataFrame({
        "InvoiceNo": ["1001"],
        "Quantity": [5]
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_schema(data, config)


def test_empty_dataset(config):
    data = pd.DataFrame(
        columns=["InvoiceNo", "Quantity", "UnitPrice"]
    )

    with pytest.raises(ValueError, match="Input dataset is empty"):
        validate_schema(data, config)


def test_additional_columns(config):
    data = pd.DataFrame({
        "InvoiceNo": ["1001"],
        "Quantity": [5],
        "UnitPrice": [12.5],
        "Country": ["Pakistan"]
    })

    validate_schema(data, config)