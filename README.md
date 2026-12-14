# Heaven or Hell: Analysis of Daily Travel Delays and Official Record Discrepancies on Rodalies de Catalunya

**Author:** Joel Ascoz Muñoz  
**Institution:** Universitat Pompeu Fabra (UPF), Barcelona, Spain  
**Contact:** `joel.ascoz01@estudiant.upf.edu`  

---

## 📋 Overview

This repository contains the dataset, data-processing pipeline, statistical analysis, and academic report for an empirical study evaluating the real-world reliability of **Rodalies de Catalunya**—specifically along **Line R2 Nord** (`Les Franqueses-Granollers Nord` / `Granollers Centre` $\leftrightarrow$ `El Clot` / `Barcelona Sants`).

By logging **43 personal commuter journeys** between **September 28, 2026, and November 24, 2026**, this project contrasts the lived daily passenger experience ("Hell") against official punctuality benchmarks published by Grupo Renfe ("Heaven"), such as their reported **1.0-minute** overall network delay and **13.1-minute** delayed-train average.

---

## 🎯 Research Questions Assessed

1. **Personal Commute Impact & Predictability:** How much cumulative and per-trip time is lost due to departure and in-transit delays, and how predictable is arrival time under varying conditions?
2. **Critical Time Windows & Risk Combinations:** Which weekdays, time slots, and operational conditions (crowding, weather, service incidents) produce the highest probability of severe delays or arriving late to morning university classes?
3. **Official Benchmark Contrast:** Do empirical delay measurements on Line R2 Nord statistically align with Rodalies official October 2026 punctuality reports (1.0-minute network mean, 3.0-minute statutory delay threshold, and 13.1-minute delayed-train mean)?

---

## 📓 Notebook Pipeline Overview

The Jupyter Notebook executes the full analytical workflow across five main stages:

1. **Data Ingestion & Schema Audit:** Loads the 43 recorded journeys across 19 raw variables covering official timetables, observed timestamps, delay metrics, journey durations, and contextual conditions.
2. **Data Cleaning & Missing-Value Governance:**
   * Normalizes empty entries (`NaN`) and evaluates missingness rates against a **1.0% threshold rule**.
   * Engineers structural features including commute `direction` (Outbound vs. Return), `time_slot` windows (`Early Peak`, `Mid Morning`, `Midday`, `Afternoon`), and in-transit drift (`travel_time_diff_exp_real`).
3. **Global Statistical Indicators & Time Accounting:** Computes parametric (mean, SD) and non-parametric (median, IQR, P90) metrics across operational subgroups and compares scheduled ride time (`1,312.0 min`) vs. actual ride time (`1,585.8 min`) vs. total lived time (`1,931.8 min`).
4. **Probability Distributions & Visual Diagnostics:**
   * **Chart 1:** Empirical PMF & CDF comparing `Sortida` (departure) vs. `Arribada` (arrival) delay buckets.
   * **Chart 2:** Departure vs. arrival parity scatter plot ($y = x$).
   * **Chart 3:** Weekday commute time decomposition (`DILLUNS` to `DIVENDRES`).
   * **Chart 4:** Crowding (`0–5` scale) and time-slot risk analysis vs. `late_to_class` outcomes.
5. **Statistical Inference & Association Rule Mining:**
   * Conducts parametric ($t$-tests) and non-parametric (Wilcoxon signed-rank tests) hypothesis testing against Renfe's official benchmarks.
   * Applies **Apriori Association Rule Mining** (`Support`, `Confidence`, `Lift`) to uncover frequent condition combinations leading to moderate (`8–15 min`) and heavy (`> 15 min`) delays.

---

## 📊 Key Findings Summary

* **88.4% Delay Rate:** While 32.6% of trains depart within Rodalies 3-minute tolerance window, **0%** arrive early/on time and only **11.6%** arrive within 3 minutes of schedule.
* **Compounding In-Transit Drift:** Trains depart an average of **8.05 min** late and arrive **14.41 min** late, losing an extra **6.37 min** en route on average.
* **Total Time Lost:** Across 43 trips, total lived time reached **32.20 hours** (`1,931.8 min`) compared to **21.87 hours** (`1,312.0 min`) scheduled—nearly **50% more time** than expected.
* **Worst Travel Windows:** **Mondays** (`19.31 min` mean arrival delay), **Tuesdays** (`15.58 min`), **Early Peak (`07:00–08:29`)**, and **Midday (`10:30–13:59`)** experience the highest delays.
* **Benchmark Refutation:** Hypothesis tests reject alignment with the 1.0-minute network average and 3.0-minute limit ($p < 0.001$), showing that an average day on Line R2 Nord statistically mirrors Renfe's **13.1-minute** delayed-train mean.

---

## 📂 Repository Structure

```text
├── analysis/
│   ├── data/
│   │   ├── processed/
│   │   │   ├── dataset_rodalies_cleaned.csv             # Final cleaned 43-row x 19-column dataset
│   │   │   └── dataset_rodalies.csv                     # Intermediate exported CSV dataset
│   │   └── raw/
│   │       └── Pet Project.xlsx                         # Original spreadsheet
│   └── rodalies_delay_analysis.ipynb                    # Complete analysis notebook
├── Heaven_or_Hell_JoelAscozMuñoz_u252126.pdf          # Final IEEE 3-page report
└── README.md                                            # Project documentation