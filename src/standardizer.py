import pandas as pd


def standardize_data(
    data: pd.DataFrame,
    config: dict
) -> pd.DataFrame:
    """Standardize column data types and string values."""

    data = data.copy()
    schema = config["schema"]
    cleaning = config["cleaning"]

    for column in schema["numeric_columns"]:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    for column in schema["datetime_columns"]:
        data[column] = pd.to_datetime(
            data[column],
            errors="coerce"
        )

    for column in schema["string_columns"]:
        data[column] = data[column].astype("string")

        if cleaning["trim_whitespace"]:
            data[column] = data[column].str.strip()

        data[column] = data[column].replace("", pd.NA)

    if "CustomerID" in data.columns:
        data["CustomerID"] = (
            data["CustomerID"]
            .str.replace(r"^(\d+)\.0+$", r"\1", regex=True)
        )

    return data