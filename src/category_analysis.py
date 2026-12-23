def run_category_analysis(df, output_dir):
    """Industry-level company count, revenue, growth and workforce analysis."""
    result = (df.groupby("industry", dropna=False)
        .agg(company_count=("company", "nunique"),
             total_revenue=("revenue", "sum"),
             average_revenue=("revenue", "mean"),
             average_growth=("growth", "mean"),
             total_workers=("workers", "sum"))
        .sort_values("total_revenue", ascending=False)
        .reset_index())
    result.to_csv(output_dir / "industry_analysis.csv", index=False)
    print(f"\n[Industry analysis] Saved {len(result)} industry groups.")
    return result
