import argparse
from pathlib import Path
from time import perf_counter

from src.config_loader import load_config
from src.ingestion import load_data
from src.schema_validator import validate_schema
from src.standardizer import standardize_data
from src.cleaner import clean_data
from src.output_writer import write_outputs
from src.report_generator import generate_report
from src.logger import setup_logger


def run_pipeline(
    input_path: str | Path,
    config_path: str | Path = "config/cleaning_rules.yaml",
    output_dir: str | Path = "data/processed",
    rejected_dir: str | Path = "data/rejected",
    report_dir: str | Path = "reports",
    log_dir: str | Path = "logs"
) -> dict:
    """Execute the complete data cleaning pipeline."""

    logger = setup_logger(log_dir)
    start_time = perf_counter()

    try:
        logger.info("Pipeline execution started")

        # Load configuration
        config = load_config(config_path)

        logger.info(
            "Pipeline: %s | Version: %s",
            config["pipeline"]["name"],
            config["pipeline"]["version"]
        )

        # Extract
        logger.info("Loading input file: %s", input_path)

        data = load_data(input_path)

        logger.info(
            "Loaded %s rows and %s columns",
            len(data),
            len(data.columns)
        )

        # Validate schema
        logger.info("Validating input schema")

        validate_schema(data, config)

        # Standardize
        logger.info("Standardizing data types")

        data = standardize_data(data, config)

        # Clean and validate
        logger.info("Applying data cleaning rules")

        cleaned, rejected, report = clean_data(
            data, config
        )

        logger.info(
            "Accepted rows: %s | Rejected rows: %s",
            len(cleaned),
            len(rejected)
        )

        # Row reconciliation
        if len(cleaned) + len(rejected) != len(data):
            raise ValueError("Row reconciliation failed.")

        # Log quality warnings
        for rule, count in report["warnings"].items():
            if count > 0:
                logger.warning(
                    "%s: %s records",
                    rule,
                    count
                )

        # Write outputs
        logger.info("Writing output files")

        output_paths = write_outputs(
            cleaned,
            rejected,
            output_dir,
            rejected_dir
        )

        # Generate quality report
        report["input_file"] = str(input_path)
        report["pipeline_version"] = config["pipeline"]["version"]
        report["execution_time_seconds"] = round(
            perf_counter() - start_time, 2
        )

        report_path = generate_report(
            report,
            report_dir
        )

        logger.info(
            "Cleaned data: %s",
            output_paths["cleaned"]
        )

        logger.info(
            "Rejected data: %s",
            output_paths["rejected"]
        )

        logger.info(
            "Quality report: %s",
            report_path
        )

        logger.info(
            "Pipeline completed successfully in %.2f seconds",
            perf_counter() - start_time
        )

        return {
            "report": report,
            "output_paths": output_paths,
            "report_path": report_path
        }

    except Exception:
        logger.exception("Pipeline execution failed")
        raise

    finally:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
            handler.close()


def main():
    parser = argparse.ArgumentParser(
        description="Configurable Data Cleaning Pipeline"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input CSV or Excel file"
    )

    parser.add_argument(
        "--config",
        default="config/cleaning_rules.yaml",
        help="Path to the YAML configuration file"
    )

    args = parser.parse_args()

    run_pipeline(
        input_path=args.input,
        config_path=args.config
    )


if __name__ == "__main__":
    main()