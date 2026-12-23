import pandas as pd

def run_growth_analysis(df, output_dir):
    data = df.copy()
    bins = [-0.000001, 100, 500, 1000, 5000, float("inf")]
    labels = ["0-100%", "100-500%", "500-1,000%", "1,000-5,000%", "Above 5,000%"]
    data["growth_band"] = pd.cut(data["growth"], bins=bins, labels=labels)
    by_growth = (data.groupby("growth_band", observed=False)
        .agg(company_count=("company", "nunique"),
             total_revenue=("revenue", "sum"),
             average_workers=("workers", "mean"))
        .reset_index())
    by_growth.to_csv(output_dir / "growth_band_analysis.csv", index=False)

    if "yrs_on_list" in data.columns:
        by_years = (data.groupby("yrs_on_list", dropna=False)
            .agg(company_count=("company", "nunique"),
                 total_revenue=("revenue", "sum"),
                 average_growth=("growth", "mean"))
            .reset_index().sort_values("yrs_on_list"))
        by_years.to_csv(output_dir / "years_on_list_analysis.csv", index=False)
    print("\n[Growth analysis] Saved growth-band and years-on-list reports.")
    return by_growth
