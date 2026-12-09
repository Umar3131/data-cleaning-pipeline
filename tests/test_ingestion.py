import pandas as pd
import pytest

from src.ingestion import load_data


def test_load_csv(tmp_path):
    file_path = tmp_path / "sales.csv"
    file_path.write_text(
        "Product,Quantity\nLaptop,5\nMouse,10",
        encoding="utf-8"
    )

    data = load_data(file_path)

    assert isinstance(data, pd.DataFrame)
    assert data.shape == (2, 2)
    assert data["Quantity"].tolist() == [5, 10]


def test_load_excel(tmp_path):
    file_path = tmp_path / "sales.xlsx"

    expected = pd.DataFrame({
        "Product": ["Laptop", "Mouse"],
        "Quantity": [5, 10]
    })

    expected.to_excel(file_path, index=False)

    data = load_data(file_path)

    pd.testing.assert_frame_equal(data, expected)


def test_missing_input_file(tmp_path):
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_data(file_path)


def test_unsupported_format(tmp_path):
    file_path = tmp_path / "sales.txt"
    file_path.write_text("Sample data", encoding="utf-8")

    with pytest.raises(ValueError, match="Unsupported file format"):
        load_data(file_path)


def test_csv_identifier_preservation(tmp_path):
    path = tmp_path / "identifiers.csv"

    path.write_text(
        "InvoiceNo,StockCode,CustomerID\n"
        "001001,00025,00178",
        encoding="utf-8"
    )

    result = load_data(path)

    assert result["InvoiceNo"].iloc[0] == "001001"
    assert result["StockCode"].iloc[0] == "00025"
    assert result["CustomerID"].iloc[0] == "00178"


def test_excel_identifier_preservation(tmp_path):
    path = tmp_path / "identifiers.xlsx"

    expected = pd.DataFrame({
        "InvoiceNo": ["001001"],
        "StockCode": ["00025"],
        "CustomerID": ["00178"]
    })

    expected.to_excel(path, index=False)

    result = load_data(path)

    assert result["InvoiceNo"].iloc[0] == "001001"
    assert result["StockCode"].iloc[0] == "00025"
    assert result["CustomerID"].iloc[0] == "00178"