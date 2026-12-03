import pandas as pd


def summarize_dataset(data: pd.DataFrame) -> pd.DataFrame:
    """Return descriptive statistics and completeness information per column."""
    summary = data.describe(include="all").transpose()
    summary["missing_count"] = data.isna().sum()
    summary["missing_percent"] = data.isna().mean().mul(100)
    summary["unique_count"] = data.nunique(dropna=True)
    return summary
