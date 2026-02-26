# F1 Data Analyzer

A command-line tool for analyzing real Formula 1 data from 1950 to 2024.
Built with Python using a modular, production-ready architecture.

## Tech Stack

| Library | Purpose |
|---|---|
| **Pandas** | Data loading, cleaning, transformation |
| **NumPy** | Statistical engine (mean, std, percentile, correlation) |
| **Matplotlib** | Dark-themed data visualizations |
| **Rich** | Beautiful terminal output with tables and colors |

## Project Structure

```
f1-analyzer/
├── data/                         # Raw CSV datasets (not tracked by git)
├── src/
│   ├── config.py                 # Centralized configuration and paths
│   ├── data_loader.py            # CSV ingestion with in-memory caching
│   ├── data_cleaner.py           # Data cleaning and type correction pipeline
│   ├── analyzers/
│   │   ├── driver_analyzer.py    # Driver statistics and comparisons
│   │   ├── team_analyzer.py      # Constructor/team season analysis
│   │   └── stats_calculator.py   # NumPy statistics engine
│   └── display/
│       ├── formatter.py          # Rich terminal tables and output
│       └── charts.py             # Matplotlib visualizations
└── main.py                       # CLI entry point (argparse)
```

## Setup

```bash
pip install -r requirements.txt
```

Download the dataset from [Kaggle — Formula 1 World Championship (1950–2024)](https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020)
and place the following CSV files inside the `data/` folder:

- `results.csv`
- `drivers.csv`
- `constructors.csv`
- `races.csv`

## Usage

```bash
# Run all analyses
python main.py

# Top 10 drivers all-time by wins
python main.py --analysis top10

# Head-to-head driver comparison
python main.py --analysis h2h --driver1 Norris --driver2 Piastri --year 2024

# Team season evolution
python main.py --analysis team --team McLaren

# Terminal output only (no charts)
python main.py --analysis top10 --no-charts
```

## Features

- **Top 10 drivers all-time** ranked by total race wins
- **Head-to-head comparison** between any two drivers on any season — wins, points, win rate, avg finish position
- **Team season evolution** — total points per season with 3-year moving average trend line
- **NumPy statistics** — mean, standard deviation, percentiles (p25/p75), grid vs finish correlation
- **In-memory caching** — CSV files are loaded once and reused across analyses
- **CLI interface** — fully parameterized via `argparse`
- **Dark-themed charts** — styled Matplotlib visualizations

## Dataset

**Formula 1 World Championship (1950–2024)** via Kaggle (rohanrao).
Contains race results, driver info, constructor data, and season history across 70+ years of F1.
