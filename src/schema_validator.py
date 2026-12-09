import pandas as pd


def validate_schema(data: pd.DataFrame, config: dict) -> None:
    """Validate the required input columns."""

    required_columns = config["schema"]["required_columns"]

    missing_columns = [
        column
        for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    if data.empty:
        raise ValueError("Input dataset is empty.")