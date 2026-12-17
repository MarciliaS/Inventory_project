# Laboratory Inventory Manager

## Project Overview

A Python-based laboratory inventory management and data processing application designed to manage reagent records, validate inventory data, and support laboratory operational workflows.

The project demonstrates practical applications of Python in laboratory data management, data quality control, file processing, and automation.

## Project Objectives

- Automate laboratory inventory management tasks.
- Identify missing and invalid inventory records.
- Maintain separation between original and validated datasets.
- Support inventory reconciliation and low-stock monitoring.
- Develop reusable and maintainable Python functions.

## Features

### Inventory Management
- Add, update, remove, and search inventory records.
- Store and retrieve inventory data using JSON.
- Monitor reagent expiration dates and stock levels.

### Data Processing
- Import and export CSV files.
- Convert CSV records into structured Python dictionaries.
- Export validated inventory datasets.
- Preserve original inventory data separately from validated records.

### Data Validation
- Identify missing reagent IDs.
- Identify missing reagent names.
- Detect missing quantities.
- Detect invalid and negative quantities.
- Generate validation summaries.
- Reconcile accepted and rejected record counts.

### Data Analysis
- Count unique inventory records.
- Identify low-stock reagents.
- Perform case-insensitive reagent searches.
- Sort inventory by reagent name, quantity, and expiration date.

### Software Design
- Modular programming.
- Reusable functions.
- Exception handling.
- Portable file paths.
- Interactive command-line interface.
- Function documentation.

## Technologies Used

- Python 3
- CSV module
- JSON module
- Pathlib
- Datetime module
- Git and GitHub
- Visual Studio Code

## Project Structure

    Inventory_project/
    ├── Laboratory_Inventory/
    │   ├── main.py
    │   └── inventory.json
    ├── CSV_Practice/
    │   ├── main.py
    │   ├── inventory_functions.py
    │   ├── inventory_export.csv
    │   └── inventory_validated.csv
    ├── .gitignore
    └── README.md

## Data Processing Workflow

1. Load the original inventory from a JSON file.
2. Export inventory records to CSV.
3. Validate reagent IDs, names, and quantities.
4. Identify and exclude invalid records.
5. Reconcile validation results against the total record count.
6. Convert accepted records into a structured inventory dictionary.
7. Search, sort, and analyze validated records.
8. Export the validated inventory to a separate CSV file.

## How to Run

### Requirements

- Python 3
- No external Python packages required.

### Run the inventory management application

From the repository root:

    python Laboratory_Inventory/main.py

### Run the CSV data processing application

From the repository root:

    python CSV_Practice/main.py

The CSV processing application requires the original JSON inventory and an existing inventory export CSV file.

## Example Validation Summary

| Validation category | Records |
|---|---:|
| Valid records | 7 |
| Negative quantities | 1 |
| Invalid quantities | 1 |
| Missing quantities | 1 |
| Total records | 10 |

This example demonstrates how the application identifies data quality issues and reconciles the number of processed records.

## Current Limitations

- Duplicate reagent IDs are not explicitly validated during CSV processing.
- CSV expiration dates are not independently validated.
- Measurement units are not standardized.
- CSV schema validation is limited.
- The application uses local file storage rather than a database.

## Future Improvements

- Data analysis using Pandas.
- Automated data quality reports.
- Inventory visualization and dashboards.
- Database integration using SQL.
- Automated unit testing.

## Relevance to Health Informatics

This project applies programming concepts to laboratory data management, with an emphasis on data integrity, validation, reconciliation, and operational efficiency.

These concepts are transferable to clinical data management, clinical research analytics, pharmaceutical laboratory operations, and health informatics.

## Disclaimer

This project is intended for educational and portfolio purposes. It is not a validated laboratory information management system (LIMS) and is not intended for regulated clinical or laboratory use.

## Author

**Marcilia Alves**

Interests: Health Informatics, Clinical Data Analytics, Python Automation, and Pharmaceutical Research.
