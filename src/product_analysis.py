def run_company_analysis(df, output_dir):
    columns = ["rank", "company", "industry", "state_l", "city",
               "revenue", "growth", "workers", "yrs_on_list"]
    available = [c for c in columns if c in df.columns]
    top_growth = df.sort_values("growth", ascending=False)[available].head(20)
    top_revenue = df.sort_values("revenue", ascending=False)[available].head(20)
    top_growth.to_csv(output_dir / "top_20_growth_companies.csv", index=False)
    top_revenue.to_csv(output_dir / "top_20_revenue_companies.csv", index=False)
    print("\n[Company analysis] Saved top 20 growth and revenue companies.")
    return top_growth, top_revenue
