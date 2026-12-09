from pathlib import Path

import yaml


def load_config(config_path: str | Path) -> dict:
    """Load and validate the pipeline configuration."""

    path = Path(config_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"Configuration file not found: {path}"
        )

    with path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError(
            "Configuration must be a dictionary."
        )

    required_sections = ["pipeline", "schema", "cleaning"]

    for section in required_sections:
        if section not in config:
            raise ValueError(
                f"Missing configuration section: {section}"
            )

    return config