import argparse
from pathlib import Path

from data_mining.load_data import load_dataset
from data_mining.summarize import summarize_dataset
from data_mining.visualize import plot_numeric_distributions


def main() -> None:
    parser = argparse.ArgumentParser(description="Explore a dataset for data mining.")
    parser.add_argument("--data", default="data/dataset.csv", help="Path to a CSV dataset.")
    parser.add_argument("--output-dir", default="outputs", help="Directory for generated results.")
    args = parser.parse_args()

    data = load_dataset(args.data)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    summary = summarize_dataset(data)
    summary.to_csv(output_dir / "summary.csv")
    has_plot = plot_numeric_distributions(data, output_dir / "numeric_distributions.png")

    print(f"Loaded {len(data)} rows and {len(data.columns)} columns from {args.data}.")
    print(f"Summary saved to {output_dir / 'summary.csv'}.")
    if has_plot:
        print(f"Numeric distributions saved to {output_dir / 'numeric_distributions.png'}.")
    else:
        print("No numeric columns found; no distribution plot was created.")


if __name__ == "__main__":
    main()
