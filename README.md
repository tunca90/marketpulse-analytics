# MarketPulse Analytics

A reproducible Python project for exploring retail transactions, assessing data quality, and developing reliable sales analytics from real-world eCommerce data.

**Status:** Exploratory analysis, data quality assessment and aggregate CSV reporting are implemented. Data cleaning, harmonization, sales KPIs and visualization remain in development.

## 1. Introduction

### Problem

Raw retail transaction data cannot be treated as a reliable measure of sales without first identifying incomplete records, cancellations, administrative adjustments, duplicates and unusual values. Inconsistent handling of these issues can distort revenue, order counts and customer-level measures.

### Objective

Develop a transparent, reproducible analytics pipeline that separates raw-data inspection, quality assessment, cleaning decisions and business metrics. Preserve the original dataset and document the assumptions behind each transformation before producing market insights.

## 2. Research questions

| Research question | Status |
| --- | --- |
| RQ1. Which data quality issues are present, and how frequently do they occur? | Initial assessment completed |
| RQ2. How can cancellation-coded transactions be distinguished from other negative-quantity records? | Initial classification completed; underlying causes require verification |
| RQ3. How do missing identifiers, duplicate records and adjustments affect the reliability of sales and customer metrics? | Planned cleaning and sensitivity analysis |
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
  D -. planned .-> E[Documented cleaning and harmonization]
  E -. planned .-> F[Sales KPIs and sensitivity analysis]
  F -. planned .-> G[Visualization and reporting]
~~~

The implemented procedure uses pandas to:

1. Load the immutable source file and inspect row count, distinct invoices and country labels.
2. Count missing values and exact duplicate rows, using raw row count as the denominator for percentages.
3. Identify negative and zero quantities and unit prices.
4. Distinguish cancellation-coded records (invoice numbers beginning with C) from other negative-quantity records using Boolean masks.
5. Inspect descriptive statistics, extreme observations, descriptions and geographical labels.
6. Export aggregate missing-value, data-quality and country-label reports.

No raw record has been deleted or altered by the implemented scripts.

### Technology

| Component | Purpose |
| --- | --- |
| Python | Reproducible analytical scripts |
| pandas | Ingestion, filtering, aggregation and CSV export |
| NumPy | Numerical processing through pandas |
| openpyxl | Excel file ingestion |
| Git and GitHub | Version control and documentation |

## 4. Results: initial data quality assessment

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

### Generated reports

- [Missing values by column](reports/missing_values.csv)
- [Data quality summary](reports/data_quality_summary.csv)
- [Country-label distribution](reports/country_distribution.csv) (raw record counts, not sales)

These are diagnostic results, not validated revenue, order or customer KPIs. Checks may overlap, and rounded percentages can display as 0.00% for very small nonzero counts.

## 5. Discussion and limitations

- Missing customer identifiers restrict customer-level analysis but do not by themselves establish that a transaction is invalid.
- Exact duplicate records require a documented business rule before removal; repeated records may have legitimate explanations.
- Cancellation codes and negative quantities are useful signals, not complete evidence of underlying transaction intent. Inventory adjustments and refunds require distinct treatment where possible.
- Zero and negative prices should be investigated rather than automatically removed.
- Country labels include unspecified and non-country categories. Counts of transaction lines must not be interpreted as sales volume or market share.
- The dataset represents one retailer and a historical observation period. Its findings should not be generalized to other retailers or current markets without additional evidence.
- Cleaning decisions, revenue definitions and customer-level metrics have not yet been validated. Results are descriptive and provisional.

## 6. Reproducibility

### Project structure

~~~text
marketpulse-analytics/
├── explore.py
├── data_quality.py
├── requirements.txt
├── .gitignore
├── README.md
└── reports/
    ├── missing_values.csv
    ├── data_quality_summary.csv
    └── country_distribution.csv
~~~

Developed and tested with Python 3.13.18, pandas 3.1.2, NumPy 2.6.0 and openpyxl 3.1.5. The dependency versions are specified in `requirements.txt`.

1. Clone this repository using its GitHub Code URL and enter the project directory.
2. Create and activate a local environment:

~~~bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p data/raw reports
~~~

3. Download the Excel file from the [UCI dataset page](https://archive.ics.uci.edu/dataset/352/online-retail) and save it at `data/raw/Online Retail.xlsx`. Keep the original file unchanged.
4. Run from the project root:

~~~bash
python explore.py
python data_quality.py
~~~

The second script regenerates the three aggregate CSV reports.

### Privacy and data handling

Keep the raw dataset, transaction-level records, customer and invoice identifiers, local diagnostic logs, virtual environment and credentials outside public version control. The repository includes aggregate reports only. No personal candidate, academic affiliation or third-party interview information is needed to reproduce this analysis.

## 7. Roadmap

- [x] Environment, data ingestion and initial exploration
- [x] Data quality checks and aggregate CSV exports
- [ ] Documented cleaning and harmonization rules
- [ ] Validation of cleaned data and sensitivity to cleaning assumptions
- [ ] Sales KPIs and market analysis
- [ ] Data visualization and dashboards
- [ ] Automation, regression tests and reproducible delivery

The project will distinguish implemented results from planned work throughout development.
