from pathlib import Path

import pandas as pd


def write_outputs(
    cleaned: pd.DataFrame,
    rejected: pd.DataFrame,
    output_dir: str | Path = "data/processed",
    rejected_dir: str | Path = "data/rejected"
) -> dict[str, Path]:
    """Write accepted and rejected records to CSV files."""

    output_dir = Path(output_dir)
    rejected_dir = Path(rejected_dir)

    output_dir.mkdir(parents=True, exist_ok=True)
    rejected_dir.mkdir(parents=True, exist_ok=True)

    cleaned_path = output_dir / "cleaned_data.csv"
    rejected_path = rejected_dir / "rejected_data.csv"

    cleaned.to_csv(
        cleaned_path,
        index=False,
        encoding="utf-8"
    )

    rejected.to_csv(
        rejected_path,
        index=False,
        encoding="utf-8"
    )

    return {
        "cleaned": cleaned_path,
        "rejected": rejected_path
    }