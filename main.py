from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.data_loading import load_data
from src.data_cleaning import clean_data
from src.sales_analysis import run_sales_analysis
from src.category_analysis import run_category_analysis
from src.product_analysis import run_company_analysis
from src.weekly_analysis import run_state_analysis
from src.monthly_analysis import run_growth_analysis
from src.visualization import create_visualizations

def main():
    print("=" * 65)
    print(" INC. 5000 COMPANY GROWTH & REVENUE ANALYSIS")
    print("=" * 65)

    raw_data = load_data(ROOT / "dataset" / "sales.csv")
    df = clean_data(raw_data)
    report_dir = ROOT / "output" / "reports"
    chart_dir = ROOT / "output" / "visualizations"
    report_dir.mkdir(parents=True, exist_ok=True)
    chart_dir.mkdir(parents=True, exist_ok=True)

    print(f"\nLoaded {len(df):,} companies and {len(df.columns)} usable columns.")
    print(f"Total reported revenue: ${df['revenue'].sum():,.0f}")
    print(f"Industries: {df['industry'].nunique()} | States: {df['state_l'].nunique()}")

    run_sales_analysis(df, report_dir)
    run_category_analysis(df, report_dir)
    run_company_analysis(df, report_dir)
    run_state_analysis(df, report_dir)
    run_growth_analysis(df, report_dir)
    create_visualizations(df, chart_dir)

    cleaned_path = report_dir / "cleaned_companies.csv"
    df.to_csv(cleaned_path, index=False)
    print("\nAnalysis completed successfully.")
    print(f"Reports: {report_dir}")
    print(f"Charts:  {chart_dir}")

if __name__ == "__main__":
    main()
