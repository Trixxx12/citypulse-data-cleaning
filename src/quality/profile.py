import pandas as pd

def profile_dataframe(df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
    total_rows = len(df)

    # Missingness per column
    missing_count = df.isna().sum()
    missing_pct = (missing_count / max(total_rows, 1)) * 100

    # Simple type info
    dtypes = df.dtypes.astype(str)

    profile = pd.DataFrame({
        "dataset": dataset_name,
        "column": df.columns,
        "dtype": dtypes.values,
        "missing_count": missing_count.values,
        "missing_pct": missing_pct.values,
        "unique_count": [df[c].nunique(dropna=True) for c in df.columns],
    })

    return profile.sort_values(["missing_pct", "column"], ascending=[False, True])
