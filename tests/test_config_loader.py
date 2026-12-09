import pytest
import yaml
from src.config_loader import load_config


def test_valid_config():
    config = load_config("config/cleaning_rules.yaml")

    assert isinstance(config, dict)
    assert "pipeline" in config
    assert "schema" in config
    assert "cleaning" in config


def test_missing_config(tmp_path):
    missing_file = tmp_path / "missing.yaml"

    with pytest.raises(FileNotFoundError):
        load_config(missing_file)

def test_invalid_config_type(tmp_path):
    config_file = tmp_path / "invalid.yaml"
    config_file.write_text("- item1\n- item2", encoding="utf-8")

    with pytest.raises(ValueError, match="Configuration must be a dictionary"):
        load_config(config_file)


def test_missing_section(tmp_path):
    config_file = tmp_path / "incomplete.yaml"
    config_file.write_text("pipeline: {}\nschema: {}", encoding="utf-8")

    with pytest.raises(ValueError, match="Missing configuration section: cleaning"):
        load_config(config_file)


def test_malformed_yaml(tmp_path):
    config_file = tmp_path / "malformed.yaml"
    config_file.write_text("pipeline: [", encoding="utf-8")

    with pytest.raises(yaml.YAMLError):
        load_config(config_file)