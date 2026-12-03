# Rodalies de Catalunya (R2 Nord) — Daily Commute Delay & Reliability Analysis

An empirical data analysis project evaluating scheduled vs. actual travel times, departure/arrival delays, and operational disruptions on the **Rodalies de Catalunya R2 Nord** commuter rail corridor between **Granollers** (`Les Franqueses-Granollers Nord` / `Granollers Centre`) and **Barcelona** (`El Clot` / `Barcelona Sants`).

## Project Overview

Official commuter rail timetables often diverge from day-to-day passenger experience. This repository contains a real-time observational dataset collected across 43 university commute journeys between September 28, 2026, and November 24, 2026, along with reproducible Python scripts to clean, analyze, and visualize service performance.

### Key Research Questions
1. **Timetable Accuracy:** How do actual departure and arrival times compare against official Renfe/Rodalies schedules?
2. **Operational & Environmental Impact:** How strongly do reported network incidents (strikes, infrastructure failures, police stops) and weather conditions drive severe delays?
3. **Temporal & Occupancy Patterns:** Which time slots and days of the week exhibit the highest congestion and schedule slippage?
4. **Commute Optimization:** What departure buffer is required to reliably arrive on time for morning university lectures?

---

## Repository Structure

```text
rodalies-r2-delay-analysis/
├── data/
│   ├── raw/
│   │   └── Pet Project.xlsx          # Original spreadsheet with live Excel formulas
│   └── processed/
│       └── rodalies_cleaned.csv      # Cleaned dataset with anomaly & null filtering
├── src/
│   ├── clean_data.py                 # Data validation, formula error removal, feature engineering
│   └── analyze_delays.py             # Summary statistics, hypothesis tests, and figure generation
├── figures/
│   └── ...                           # Generated plots for the IEEE-format report
├── report/
│   └── rodalies_commute_report.pdf   # 3-page IEEE proceedings style report
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
