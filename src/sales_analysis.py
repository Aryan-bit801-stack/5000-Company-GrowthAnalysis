import pandas as pd

def run_sales_analysis(df, output_dir):
    summary = pd.DataFrame([
        ("Company count", len(df)),
        ("Total revenue (USD)", df["revenue"].sum()),
        ("Average revenue (USD)", df["revenue"].mean()),
        ("Median revenue (USD)", df["revenue"].median()),
        ("Average growth (%)", df["growth"].mean()),
        ("Median growth (%)", df["growth"].median()),
        ("Total employees", df["workers"].sum()),
        ("Average employees per company", df["workers"].mean()),
        ("Industries represented", df["industry"].nunique()),
        ("States represented", df["state_l"].nunique()),
    ], columns=["Metric", "Value"])
    summary.to_csv(output_dir / "overall_summary.csv", index=False)
    print("\n[Overall summary]")
    for _, row in summary.iterrows():
        print(f"{row['Metric']}: {row['Value']:,.2f}" if isinstance(row["Value"], (int, float)) else f"{row['Metric']}: {row['Value']}")
    return summary
