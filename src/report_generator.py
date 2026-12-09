import json
from datetime import datetime, timezone
from pathlib import Path


def generate_report(
    report: dict,
    report_dir: str | Path = "reports"
) -> Path:
    """Generate a JSON data quality report."""

    report_dir = Path(report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    report = report.copy()

    input_rows = report["input_rows"]
    accepted_rows = report["accepted_rows"]
    rejected_rows = report["rejected_rows"]

    if accepted_rows + rejected_rows != input_rows:
        raise ValueError("Row reconciliation failed.")

    report["generated_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    report["acceptance_rate_percent"] = (
        round(accepted_rows / input_rows * 100, 2)
        if input_rows else 0.0
    )

    report["rejection_rate_percent"] = (
        round(rejected_rows / input_rows * 100, 2)
        if input_rows else 0.0
    )

    report["row_reconciliation_passed"] = True

    report_path = report_dir / "data_quality_report.json"

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report_path