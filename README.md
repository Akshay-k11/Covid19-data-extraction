Key Features

Fetch both current and historical COVID-19 data from API.

Store daily snapshots for trend analysis (CSV/JSON).

Data aggregation: country-wise, continent-wise totals, growth rates.

Generate automated reports with top countries, daily trends, and graphs.

Error handling & logging for API failures, missing data, or I/O issues.

Configurable project using YAML files.

covid_tracker/
│
├── data/
│   ├── raw/                 # Daily API snapshots
│   └── processed/           # Aggregated CSV/JSON/Excel
│
├── config/
│   └── config.yaml           # API URLs, file paths, logging, visualization settings
│
├── logs/                     # Logs for API failures or script runs
│
├── covid_tracker/
│   ├── __init__.py
│   ├── api_client.py         # Handles current & historical API requests
│   ├── data_parser.py        # Parse & clean raw JSON data
│   ├── aggregator.py         # Aggregates data by country, continent, totals
│   ├── file_writer.py        # Write CSV, JSON, Excel
│   ├── reporter.py           # Generate insights, top countries, trends
│   ├── visualizer.py         # Plot daily trends, bar charts, growth curves
│   └── main.py               # Orchestrates the full pipeline
│
├── requirements.txt
├── README.md
└── .gitignore
