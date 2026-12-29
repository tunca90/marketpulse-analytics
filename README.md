# MarketPulse Analytics

MarketPulse Analytics is a Python-based eCommerce analytics project designed to turn real retail transaction data into reproducible data quality assessments, market insights, and automated reports. The project is being developed into a pipeline for data harmonization, sales KPI calculation, and visualization.

**Status:** In development. Exploratory data analysis, data quality assessment, and CSV reporting are implemented. Data cleaning, harmonization, and sales KPI analysis are planned next.

## Implemented features

- Load and inspect the original Excel dataset with pandas.
- Measure missing values and exact duplicate rows.
- Identify negative and zero quantities and prices without automatically deleting them.
- Distinguish cancellation-coded records from other negative-quantity records.
- Inspect extreme values and country-label distributions.
- Export three reproducible CSV reports.

No raw records have been deleted or altered yet.

## Dataset

Chen, D. (2015). [Online Retail](https://archive.ics.uci.edu/dataset/352/online-retail) [Dataset]. UCI Machine Learning Repository. DOI: [10.24432/C5BW33](https://doi.org/10.24432/C5BW33).

- Real transactions from a UK-based online retailer, December 2010–December 2011.
- 541,909 raw line-item records and 8 columns.
- Prices are in GBP.
- Dataset licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). The original dataset is not included in this repository.
- The published CSV reports are derived aggregates calculated from the original dataset by this project, not original transaction-level records. They are attributed to the source above.

## Initial data-quality findings

| Check | Result |
| --- | ---: |
| Raw records | 541,909 |
| Distinct country labels | 38 |
| Missing customer IDs | 135,080 (24.93%) |
| Missing product descriptions | 1,454 (0.27%) |
| Exact duplicate rows after the first occurrence | 5,268 (0.97%) |
| Negative-quantity records | 10,624 |
| Cancellation-coded records | 9,288 |
| Negative-quantity records without cancellation code | 1,336 |
| Zero unit prices | 2,515 |
| Negative unit prices | 2 |

All 1,336 negative-quantity records without a cancellation code have zero unit prices and missing customer IDs. Some descriptions indicate stock adjustments or damage, but many are missing, so their exact causes remain uncertain.

Counts refer to raw records, not validated orders or revenue. The checks can overlap, and country labels include non-country or unspecified categories. Rounded percentages may display as 0.00% for very small nonzero counts.

## Project structure

```text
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
```

The raw dataset and virtual environment are excluded from Git. Keep transaction-level records, including customer and invoice identifiers, local; publish aggregate analytics rather than individual records.

## Run locally

Developed and tested with Python 3.13.18, pandas 3.1.2, NumPy 2.6.0, and openpyxl 3.1.5.

```bash
git clone https://github.com/tunca90/marketpulse-analytics.git
cd marketpulse-analytics
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p data/raw reports
```

Download the Excel file from the [UCI dataset page](https://archive.ics.uci.edu/dataset/352/online-retail) and place it at `data/raw/Online Retail.xlsx`. Keep the original file unchanged.

```bash
python explore.py
python data_quality.py
```

Run the commands from the project root. The scripts print the initial findings and the second script regenerates the CSV reports.

## Reports

- [Missing values by column](reports/missing_values.csv)
- [Data quality summary](reports/data_quality_summary.csv)
- [Country-label distribution](reports/country_distribution.csv) (raw record counts, not sales)

## Roadmap

- [x] Python environment, ingestion, initial inspection
- [x] Exploratory analysis, data quality checks, CSV reporting
- [ ] Data cleaning and harmonization
- [ ] KPI calculation and market analysis
- [ ] Data visualization
- [ ] Automation, validation, and testing
- [ ] Documentation and reproducible delivery

## Author

Ahmet Tunca — M.A. student in Cognitive, Digital and Empirical English Studies, RWTH Aachen University.
