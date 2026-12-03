from math import ceil
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_numeric_distributions(data: pd.DataFrame, output_path: str | Path) -> bool:
    """Save histograms for numeric columns. Return False if there are none."""
    numeric_data = data.select_dtypes(include="number").dropna(axis=1, how="all")
    if numeric_data.empty or numeric_data.shape[1] == 0:
        return False

    column_count = min(numeric_data.shape[1], 2)
    row_count = ceil(numeric_data.shape[1] / column_count)
    axes = numeric_data.hist(
        figsize=(10, 4 * row_count),
        layout=(row_count, column_count),
        bins="auto",
    )
    figure = axes[0][0].get_figure()
    figure.tight_layout()
    figure.savefig(output_path)
    plt.close(figure)
    return True
