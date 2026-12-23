import pandas as pd

REQUIRED_COLUMNS = [
    "rank", "workers", "company", "state_l", "city",
    "growth", "revenue", "industry"
]

def clean_data(df):
    if df is None or df.empty:
        raise ValueError("The input dataset is empty.")

    data = df.copy()
    data.columns = [str(c).strip() for c in data.columns]

    # Remove source/widget metadata fields; they are not analysis variables.
    data = data.loc[:, ~data.columns.str.startswith("_")]

    missing = [c for c in REQUIRED_COLUMNS if c not in data.columns]
    if missing:
        raise ValueError(
            f"Missing required dataset columns: {missing}. "
            f"Available columns: {data.columns.tolist()}"
        )

    for col in ["rank", "workers", "growth", "revenue", "yrs_on_list", "id"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    for col in ["company", "state_l", "state_s", "city", "metro", "industry", "url"]:
        if col in data.columns:
            data[col] = data[col].astype("string").str.strip()
            data[col] = data[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    data = data.dropna(subset=["company", "industry", "revenue", "growth"])
    data["workers"] = data["workers"].fillna(0)
    data["rank"] = data["rank"].fillna(data["rank"].median())
    data["revenue"] = data["revenue"].clip(lower=0)
    data["workers"] = data["workers"].clip(lower=0)
    data["growth"] = data["growth"].clip(lower=0)
    data = data.drop_duplicates(subset=["company"], keep="first")
    return data.reset_index(drop=True)
