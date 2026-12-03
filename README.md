# DM_PETPROJECT_JOELASCOZ

Data-mining project for a university subject. The project is set up to explore a
dataset once it is provided; the existing project focus is commuter train delays
and service reliability on Rodalies de Catalunya (Línia R2 Nord:
Granollers–Aeroport).

## Assignment message

<!-- Copy the assignment or project message here. -->

## Dataset

Place the dataset in `data/` and save it as `dataset.csv`, or pass a different
CSV path to the command. Keep the original data unchanged. The starter analysis
does not assume any column names: it reports a general summary and plots
distributions for numeric columns.

## Setup and run

Use Python 3.10 or newer:

```bash
python -m pip install -r requirements.txt
python main.py
```

To select a different CSV file or output directory:

```bash
python main.py --data data/my_dataset.csv --output-dir outputs
```

The program prints the dataset dimensions and saves `summary.csv` and, when
numeric columns are present, `numeric_distributions.png` in the output
directory.

## Project files

- `main.py` runs the analysis workflow.
- `data_mining/load_data.py` reads a CSV dataset.
- `data_mining/summarize.py` creates a general-purpose column summary.
- `data_mining/visualize.py` plots distributions of numeric columns.
- `data/` is for the supplied dataset; `outputs/` is for generated results.

The analysis can be extended once the dataset and assignment requirements are
available.
