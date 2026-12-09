# Configurable Data Cleaning and Validation Pipeline

A modular Python-based ETL pipeline for ingesting,
standardizing, validating, and processing retail
transaction data using configurable data quality rules.

## Project Overview

This project demonstrates an end-to-end batch data
processing pipeline built using Python and Pandas.

The pipeline separates accepted and rejected records,
generates structured data quality reports, and maintains
execution logs for monitoring and troubleshooting.

## Key Features

- CSV and Excel data ingestion
- YAML-driven data quality rules
- Required-column schema validation
- Data type standardization
- Source identifier preservation
- Missing value detection
- Duplicate record detection
- Configurable warning and rejection policies
- Accepted and rejected record separation
- Row reconciliation
- JSON data quality reporting
- Console and file logging
- Command-line interface
- 44 passing automated tests

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data processing |
| PyYAML | Configuration management |
| OpenPyXL | Excel ingestion |
| Pytest | Automated testing |
| Git | Version control |
| JSON | Quality reporting |
| CSV | Processed data storage |

## Pipeline Architecture

```mermaid
flowchart TD
    A[Raw CSV or Excel] --> B[Data Ingestion]
    B --> C[Schema Validation]
    C --> D[Data Standardization]
    D --> E[Cleaning and Validation Engine]
    F[YAML Configuration] --> C
    F --> D
    F --> E
    E --> G[Accepted Records]
    E --> H[Rejected Records]
    E --> I[Data Quality Report]
    J[Main Pipeline] --> K[Execution Logs]
```

## Project Structure

```text
data-cleaning-pipeline/
├── config/
│   └── cleaning_rules.yaml
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
├── exploration/
│   └── inspect_dataset.py
├── logs/
├── reports/
├── src/
│   ├── config_loader.py
│   ├── ingestion.py
│   ├── schema_validator.py
│   ├── standardizer.py
│   ├── cleaner.py
│   ├── output_writer.py
│   ├── report_generator.py
│   └── logger.py
├── tests/
│   ├── test_config_loader.py
│   ├── test_ingestion.py
│   ├── test_schema_validator.py
│   ├── test_standardizer.py
│   ├── test_cleaner.py
│   ├── test_output_writer.py
│   ├── test_report_generator.py
│   ├── test_logger.py
│   └── test_pipeline.py
├── main.py
├── requirements.txt
├── .gitignore
└── readme.md
```

Runtime data, reports, and logs are excluded from
version control and generated locally.

## Dataset

The project uses the Online Retail dataset from the
UCI Machine Learning Repository.

Dataset source:
https://archive.ics.uci.edu/dataset/352/online+retail

- Records: 541,909
- Columns: 8
- Domain: Retail transactions
- Source format: Excel

The dataset is not included in this repository.

Download the dataset and place the Excel file at:

```text
data/raw/online_retail.xlsx
```

## Installation

Python 3.13.7 was used during development.

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Pipeline Execution

Run the pipeline from the project root:

```powershell
python main.py --input data/raw/online_retail.xlsx
```

Use a custom configuration:

```powershell
python main.py --input data/raw/online_retail.xlsx --config config/cleaning_rules.yaml
```

## Configuration

Data quality policies are defined in:

```text
config/cleaning_rules.yaml
```

Supported rule actions:

- warn: Record the violation without rejecting the row.
- reject: Move the affected row to the rejected output.
- ignore: Count the violation without warning or rejection.

Missing mandatory values are rejected by default.

Potentially legitimate business transactions, such as
returns and cancellations, are retained with warnings
under the default configuration.

## Execution Results

Results from the latest local execution:

| Metric | Result |
|---|---:|
| Input records | 541,909 |
| Accepted records | 541,909 |
| Rejected records | 0 |
| Acceptance rate | 100% |
| Execution time | 59.13 seconds |
| Automated tests passed | 44 |
| Row reconciliation | Passed |

Execution time is hardware-dependent.

## Data Quality Findings

| Rule | Detected records |
|---|---:|
| Missing CustomerID | 135,080 |
| Missing Description | 1,454 |
| Duplicate candidates | 5,268 |
| Negative quantities | 10,624 |
| Extreme quantities | 5 |
| Negative unit prices | 2 |
| Zero unit prices | 2,515 |

Rule violation counts may overlap.

A 100% acceptance rate does not indicate perfect data
quality. It indicates that all records passed the
configured rejection criteria.

## Generated Outputs

| Output | Location |
|---|---|
| Accepted records | data/processed/cleaned_data.csv |
| Rejected records | data/rejected/rejected_data.csv |
| Quality report | reports/data_quality_report.json |
| Execution logs | logs/pipeline.log |

## Automated Testing

Run the complete test suite:

```powershell
python -m pytest -v
```

Verified result:

```text
44 passed
```

Testing covers individual pipeline components,
identifier preservation, error handling, output
generation, and end-to-end pipeline execution.

## Current Limitations

- Designed for local batch processing.
- Data is processed in memory.
- Business rules are tailored to the retail dataset.
- Configuration validation is currently basic.
- Output files are overwritten during subsequent runs.
- Output publication is not atomic.
- Concurrent execution is not supported.
- Identifier formatting already lost in source files
  cannot be recovered automatically.
- The extreme quantity threshold is provisional.

## Future Improvements

- Comprehensive configuration validation
- Atomic output publication
- Incremental data processing
- Database integration
- Pipeline orchestration
- Automated CI testing

## Author

Umar Asim Alvi

Computer Science Graduate | Data Engineering

## Project Status

Version 1.0.0

Functional implementation, automated testing,
and full dataset execution completed.