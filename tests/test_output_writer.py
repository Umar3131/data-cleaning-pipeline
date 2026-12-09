import pandas as pd

from src.output_writer import write_outputs


def test_output_files_created(tmp_path):
    cleaned = pd.DataFrame({
        "InvoiceNo": ["1001"],
        "Quantity": [5]
    })

    rejected = pd.DataFrame({
        "InvoiceNo": [None],
        "Quantity": [10],
        "rejection_reason": ["missing_InvoiceNo"]
    })

    paths = write_outputs(
        cleaned,
        rejected,
        tmp_path / "processed",
        tmp_path / "rejected"
    )

    assert paths["cleaned"].is_file()
    assert paths["rejected"].is_file()


def test_output_contents(tmp_path):
    cleaned = pd.DataFrame({
        "Quantity": [5, 10]
    })

    rejected = pd.DataFrame({
        "Quantity": [-5],
        "rejection_reason": ["negative_quantity"]
    })

    paths = write_outputs(
        cleaned,
        rejected,
        tmp_path / "processed",
        tmp_path / "rejected"
    )

    actual_cleaned = pd.read_csv(paths["cleaned"])
    actual_rejected = pd.read_csv(paths["rejected"])

    pd.testing.assert_frame_equal(
        actual_cleaned, cleaned
    )

    pd.testing.assert_frame_equal(
        actual_rejected, rejected
    )


def test_empty_rejected_output(tmp_path):
    cleaned = pd.DataFrame({
        "Quantity": [5]
    })

    rejected = pd.DataFrame(
        columns=["Quantity", "rejection_reason"]
    )

    paths = write_outputs(
        cleaned,
        rejected,
        tmp_path / "processed",
        tmp_path / "rejected"
    )

    result = pd.read_csv(paths["rejected"])

    assert result.empty
    assert list(result.columns) == [
        "Quantity",
        "rejection_reason"
    ]