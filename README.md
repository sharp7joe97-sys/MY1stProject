# NYC Taxi Data Engineering Pipeline

## Overview

An end-to-end ETL (Extract, Transform, Load) data engineering project built with Python to process NYC Yellow Taxi trip data.

This project demonstrates practical data engineering skills, including data extraction, data cleaning, transformation, database integration, and automated testing.

The pipeline extracts transportation data, processes and validates records, engineers additional analytical features, and loads the transformed data into a SQLite database.

## Technologies Used

- **Python:** Pipeline development and data processing
- **Pandas:** Data cleaning and transformation
- **SQL:** Data analysis and querying
- **SQLite:** Relational database storage
- **SQLAlchemy:** Database integration
- **PyArrow:** Parquet file processing
- **Pytest:** Automated testing
- **GitHub Codespaces:** Cloud-based development environment

## Pipeline Architecture

NYC Yellow Taxi Dataset
↓
Data Extraction (Python)
↓
Raw Data Storage (Parquet)
↓
Data Transformation (Pandas)
↓
Data Validation
↓
Database Loading (SQLite)
↓
SQL Analytics

## Key Features

- Extracted NYC Yellow Taxi trip data from a public dataset.
- Processed a 10,000-record development sample.
- Removed missing and invalid records.
- Filtered invalid trip distances and fare amounts.
- Calculated trip duration in minutes.
- Loaded transformed records into a SQLite database.
- Implemented automated tests using Pytest.

## Project Structure

```text
MY1stProject/
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── sql/
│   └── analytics.sql
├── data/
│   ├── raw/
│   └── processed/
├── requirements.txt
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/sharp7joe97-sys/MY1stProject.git
cd MY1stProject
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python src/main.py
```

Run automated tests:

```bash
python -m pytest -v
```

## Testing Results

- Automated test cases: 1
- Passing tests: 1
- Test framework: Pytest

## Future Development

Planned improvements include:

- Apache Airflow integration for pipeline orchestration.
- PostgreSQL integration for relational data warehousing.
- AWS S3 integration for cloud storage.
- Great Expectations for advanced data quality validation.
- dbt for modular SQL transformations.
- Incremental data loading.
- Business intelligence dashboard development.

## Author

Aspiring Data Engineer focused on Python, SQL, cloud technologies, ETL pipelines, and modern data engineering architecture.

**GitHub:** [sharp7joe97-sys](https://github.com/sharp7joe97-sys)