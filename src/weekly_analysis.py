def run_state_analysis(df, output_dir):
    """Geographic/state analysis (the dataset has no order dates or weeks)."""
    result = (df.groupby(["state_l", "state_s"], dropna=False)
        .agg(company_count=("company", "nunique"),
             total_revenue=("revenue", "sum"),
             average_growth=("growth", "mean"),
             total_workers=("workers", "sum"))
        .sort_values("total_revenue", ascending=False)
        .reset_index())
    result.to_csv(output_dir / "state_analysis.csv", index=False)
    print(f"\n[State analysis] Saved {len(result)} state groups.")
    return result
