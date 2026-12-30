# MarketPulse Analytics

A reproducible Python project for exploring retail transactions, assessing data quality, and developing reliable sales analytics from real-world eCommerce data.

**Status:** Data ingestion, exploratory analysis, data quality assessment, cleaning, harmonization, validation checks and aggregate CSV reporting are implemented. Sales KPI analysis, visualization and sensitivity analysis remain in development.

## 1. Introduction

### Problem

Raw retail transaction data cannot be treated as a reliable measure of sales without first identifying incomplete records, cancellations, administrative adjustments, duplicates and unusual values. Inconsistent handling of these issues can distort revenue, order counts and customer-level measures.

### Objective

Develop a transparent, reproducible analytics pipeline that separates raw-data inspection, quality assessment, cleaning decisions and business metrics. Preserve the original dataset and document the assumptions behind each transformation before producing market insights.

## 2. Research questions

| Research question | Status |
| --- | --- |
| RQ1. Which data quality issues are present, and how frequently do they occur? | Initial assessment completed |
| RQ2. How can cancellation-coded transactions be distinguished from other negative-quantity records? | Rule-based classification implemented; underlying causes require verification |
| RQ3. How do missing identifiers, duplicate records and adjustments affect the reliability of sales and customer metrics? | Cleaning rules implemented and audited; metric sensitivity analysis planned |
| RQ4. Which trends and market differences emerge after the dataset is harmonized? | Planned KPI analysis and visualization |

The questions guide the analytical workflow. Initial descriptive findings do not establish causal relationships.

## 3. Data and methodology

### Dataset

Chen, D. (2015). [Online Retail](https://archive.ics.uci.edu/dataset/352/online-retail) [Dataset]. UCI Machine Learning Repository. DOI: [10.24432/C5BW33](https://doi.org/10.24432/C5BW33).

- Real transactions from a UK-based online retailer, December 2010–December 2011.
- 541,909 raw line-item records and 8 columns.
- Prices are denominated in GBP.
- Dataset licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- The original dataset is not included in this repository. Published reports contain derived aggregates, attributed to the dataset above.

### Analytical procedure

~~~mermaid
flowchart TD
  A[Original Excel dataset] --> B[Ingestion and exploratory inspection]
  B --> C[Data quality checks]
  C --> D[Aggregate diagnostic reports]
  D --> E[Documented cleaning and harmonization]
  E --> V[Validation and local cleaned CSV]
  V --> R[Aggregate cleaning reports]
  V -. planned .-> F[Sales KPIs and sensitivity analysis]
  F -. planned .-> G[Visualization and reporting]
~~~

The implemented procedure uses pandas to:

1. Load the immutable source file and inspect row count, distinct invoices and country labels.
2. Count missing values and exact duplicate rows, using raw row count as the denominator for percentages.
3. Identify negative and zero quantities and unit prices.
4. Distinguish cancellation-coded records (invoice numbers beginning with C) from other negative-quantity records using Boolean masks.
5. Inspect descriptive statistics, extreme observations, descriptions and geographical labels.
6. Export aggregate missing-value, data-quality and country-label reports.
7. Create a separate working copy, keep the first occurrence of exact duplicate rows, and retain missing customer identifiers with an availability flag.
8. Preserve original product descriptions and country labels. Add a reporting description (Unknown for missing values) and standardize three country aliases using an explicit mapping.
9. Classify transaction lines using cancellation codes, quantity and unit-price checks, and standardize the invoice, product and customer identifier types.
10. Validate row counts and completeness of derived labels, measure residual duplicates, export a private cleaned CSV, and publish aggregate cleaning and transaction-class reports.

The source Excel file remains unchanged. The duplicate-removal rule is a documented analytical assumption, not proof that every exact duplicate was erroneous.

### Cleaning and harmonization rules

| Issue | Rule |
| --- | --- |
| Exact duplicate rows | Keep the first occurrence; remove subsequent exact duplicates from the working copy. |
| Missing customer identifier | Retain the record; flag identifier availability for customer-level analysis. |
| Missing product description | Preserve the source field; use `Unknown` in a separate reporting field. |
| Country aliases | Map EIRE to Ireland, RSA to South Africa and USA to United States; retain other labels, including unspecified categories. |
| Identifier data types | Convert invoice and stock codes to string, customer identifiers to nullable Int64. |
| Transaction classification | Apply the mutually exclusive rules below; retain all remaining records for analysis and review. |

| Transaction class | Definition |
| --- | --- |
| Cancellation | Invoice number starts with C. |
| Other negative quantity | Negative quantity without a cancellation code. |
| Sales candidate | Non-cancellation record with positive quantity and positive unit price. |
| Review | All remaining records. |

Classification does not confirm that every sales candidate is a merchandise sale or that every other negative record is an inventory adjustment.

### Technology

| Component | Purpose |
| --- | --- |
| Python | Reproducible analytical scripts |
| pandas | Ingestion, filtering, aggregation and CSV export |
| NumPy | Numerical processing through pandas |
| openpyxl | Excel file ingestion |
| Git and GitHub | Version control and documentation |

## 4. Results

### Initial data quality assessment

| Check | Result |
| --- | ---: |
| Raw records | 541,909 |
| Distinct country labels | 38 |
| Missing customer IDs | 135,080 (24.93%) |
| Missing product descriptions | 1,454 (0.27%) |
| Exact duplicate rows after the first occurrence | 5,268 (0.97%) |
| Negative-quantity records | 10,624 (1.96%) |
| Cancellation-coded records | 9,288 (1.71%) |
| Negative-quantity records without cancellation code | 1,336 (0.25%) |
| Zero quantities | 0 |
| Zero unit prices | 2,515 (0.46%) |
| Negative unit prices | 2 |

The initial local inspection also reported that all 1,336 non-cancellation negative-quantity records have zero unit prices and missing customer IDs. Some descriptions suggest stock adjustments or damage, but many are missing, so the exact causes remain uncertain. The diagnostic script reproduces these joint checks without publishing individual records.

### Cleaning and harmonization results

| Metric | Before | After |
| --- | ---: | ---: |
| Rows | 541,909 | 536,641 |
| Columns | 8 | 14 |
| Exact duplicate rows after the first occurrence | 5,268 | 0 |
| Missing customer identifiers | 135,080 | 135,037 |
| Distinct country labels | 38 | 38 |

The original Description field retains 1,454 missing values; the separate reporting description has no missing values. The six derived fields record customer ID availability, reporting descriptions, cancellation and negative-quantity flags, transaction class and standardized country labels. Row-count and derived-field completeness assertions passed in the local run; the final duplicate count was zero.

| Transaction class | Records |
| --- | ---: |
| Sales candidate | 524,878 |
| Cancellation | 9,251 |
| Other negative quantity | 1,336 |
| Review | 1,176 |
| Total | 536,641 |

The review group contains 1,174 zero-price records and two negative-price records; none has zero quantity. These counts are transaction lines, not unique orders or revenue.

### Generated reports

- [Missing values by column](reports/missing_values.csv)
- [Data quality summary](reports/data_quality_summary.csv)
- [Country-label distribution](reports/country_distribution.csv) (raw record counts, not sales)
- [Cleaning summary](reports/cleaning_summary.csv) (before/after counts)
- [Transaction distribution](reports/transaction_distribution.csv) (classified, deduplicated record counts)

These are diagnostic results, not validated revenue, order or customer KPIs. Checks may overlap, and rounded percentages can display as 0.00% for very small nonzero counts.

## 5. Discussion and limitations

- Missing customer identifiers restrict customer-level analysis but do not by themselves establish that a transaction is invalid.
- The implemented duplicate-removal assumption may exclude legitimate repeated records. Quantify its effect on future KPI calculations in a sensitivity analysis.
- Cancellation codes and negative quantities are useful signals, not complete evidence of underlying transaction intent. Inventory adjustments and refunds require distinct treatment where possible.
- Zero and negative prices should be investigated rather than automatically removed.
- Country labels include unspecified and non-country categories. Counts of transaction lines must not be interpreted as sales volume or market share.
- The dataset represents one retailer and a historical observation period. Its findings should not be generalized to other retailers or current markets without additional evidence.
- Basic structural validation checks passed in the local run. The business meaning of ambiguous transactions, the validity of cleaning assumptions, revenue definitions and customer-level metrics require further investigation. Results are descriptive and provisional.

## 6. Reproducibility

### Project structure

~~~text
marketpulse-analytics/
├── explore.py
├── data_quality.py
├── data_cleaning.py
├── requirements.txt
├── .gitignore
├── README.md
└── reports/
    ├── missing_values.csv
    ├── data_quality_summary.csv
    ├── country_distribution.csv
    ├── cleaning_summary.csv
    └── transaction_distribution.csv
~~~

Developed and tested with Python 3.13.18, pandas 3.1.2, NumPy 2.6.0 and openpyxl 3.1.5. The dependency versions are specified in `requirements.txt`.

1. Clone this repository using its GitHub Code URL and enter the project directory.
2. Create and activate a local environment:

~~~bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p data/raw data/processed reports
~~~

3. Download the Excel file from the [UCI dataset page](https://archive.ics.uci.edu/dataset/352/online-retail) and save it at `data/raw/Online Retail.xlsx`. Keep the original file unchanged.
4. Run from the project root:

~~~bash
python explore.py
python data_quality.py
python data_cleaning.py
~~~

The diagnostic script regenerates three aggregate reports. The cleaning script writes `data/processed/online_retail_cleaned.csv` locally and regenerates two aggregate reports. CSV does not preserve pandas dtypes; future analytical scripts must explicitly restore identifier and date types when loading it.

### Privacy and data handling

Keep the raw dataset, transaction-level records, customer and invoice identifiers, local diagnostic logs, private learning PDFs, virtual environment and credentials outside public version control. The repository includes aggregate reports only. No personal candidate, academic affiliation or third-party interview information is needed to reproduce this analysis.

## 7. Roadmap

- [x] Environment, data ingestion and initial exploration
- [x] Data quality checks and aggregate CSV exports
- [x] Documented cleaning and harmonization rules
- [x] Structural validation checks and cleaning audit reports
- [ ] Sensitivity analysis of cleaning assumptions
- [ ] Sales KPIs and market analysis
- [ ] Data visualization and dashboards
- [ ] Automation, regression tests and reproducible delivery

The project will distinguish implemented results from planned work throughout development.
