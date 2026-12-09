from pathlib import Path

import pandas as pd


def load_data(file_path: str | Path) -> pd.DataFrame:
    """Load data from a supported input file."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"Input file not found: {path}"
        )

    extension = path.suffix.lower()

    identifier_types = {
        "InvoiceNo": "string",
        "StockCode": "string",
        "CustomerID": "string"
    }

    if extension == ".csv":
        data = pd.read_csv(
            path,
            dtype=identifier_types
        )

    elif extension == ".xlsx":
        data = pd.read_excel(
            path,
            engine="openpyxl",
            dtype=identifier_types
        )

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    return data