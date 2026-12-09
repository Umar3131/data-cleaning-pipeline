import pandas as pd


def clean_data(
    data: pd.DataFrame,
    config: dict
) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """Apply cleaning rules and separate rejected records."""

    data = data.copy().reset_index(drop=True)

    schema = config["schema"]
    rules = config["cleaning"]

    rejected_mask = pd.Series(False, index=data.index)
    rejection_reasons = pd.Series(
        "", index=data.index, dtype="string"
    )

    report = {
        "input_rows": len(data),
        "rule_violations": {},
        "warnings": {}
    }

    def apply_rule(name, mask, action):
        nonlocal rejected_mask, rejection_reasons

        if action not in {"warn", "reject", "ignore"}:
            raise ValueError(f"Unsupported action: {action}")

        mask = mask.fillna(False).astype(bool)
        count = int(mask.sum())

        report["rule_violations"][name] = count

        if action == "warn":
            report["warnings"][name] = count

        elif action == "reject":
            rejected_mask |= mask

            rejection_reasons.loc[mask] += name + "; "

    # Mandatory fields
    for column in schema["non_nullable_columns"]:
        apply_rule(
            f"missing_{column}",
            data[column].isna(),
            "reject"
        )

    # Optional missing values
    for column, action in rules["missing_values"].items():
        apply_rule(
            f"missing_{column}",
            data[column].isna(),
            action
        )

    # Duplicate records
    apply_rule(
        "duplicate_rows",
        data.duplicated(keep="first"),
        rules["duplicates"]["action"]
    )

    # Quantity rules
    quantity_rules = rules["quantity"]

    apply_rule(
        "negative_quantity",
        data["Quantity"] < 0,
        quantity_rules["negative"]
    )

    apply_rule(
        "zero_quantity",
        data["Quantity"] == 0,
        quantity_rules["zero"]
    )

    apply_rule(
        "extreme_quantity",
        data["Quantity"].abs()
        > quantity_rules["extreme_threshold"],
        quantity_rules["extreme_action"]
    )

    # Unit price rules
    price_rules = rules["unit_price"]

    apply_rule(
        "negative_unit_price",
        data["UnitPrice"] < 0,
        price_rules["negative"]
    )

    apply_rule(
        "zero_unit_price",
        data["UnitPrice"] == 0,
        price_rules["zero"]
    )

    # Separate accepted and rejected records
    cleaned = data.loc[~rejected_mask].copy()
    rejected = data.loc[rejected_mask].copy()

    rejected["rejection_reason"] = (
        rejection_reasons.loc[rejected_mask]
        .str.rstrip("; ")
    )

    report["accepted_rows"] = len(cleaned)
    report["rejected_rows"] = len(rejected)

    return cleaned, rejected, report