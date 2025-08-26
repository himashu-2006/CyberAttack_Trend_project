import pandas as pd

def load_data(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path, parse_dates=["date"])
    required = {"date","sector","vector","incidents"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df

def summarize_by_sector(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("sector", as_index=False)["incidents"].sum().sort_values("incidents", ascending=False)

def summarize_by_vector(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("vector", as_index=False)["incidents"].sum().sort_values("incidents", ascending=False)

def summarize_by_year(df: pd.DataFrame) -> pd.DataFrame:
    tmp = df.copy()
    tmp["year"] = tmp["date"].dt.year
    return tmp.groupby("year", as_index=False)["incidents"].sum().sort_values("year")
