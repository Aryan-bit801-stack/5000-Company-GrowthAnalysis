# Inc. 5000 Company Growth & Revenue Analysis

A modular Python analysis project adapted to the supplied 2014 Inc. 5000 company dataset.

## Dataset
Place `sales.csv` in `dataset/`. The included dataset has 5,000 company records. It contains rank, company, industry, state/city, growth, revenue, workers and years on list. It does **not** contain order dates, product sales or weekly/monthly transaction history.

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Modules
- `data_loading.py`: reads the CSV.
- `data_cleaning.py`: removes source metadata, validates actual dataset columns and cleans values.
- `sales_analysis.py`: overall company/revenue/workforce KPIs.
- `category_analysis.py`: industry-level analysis.
- `product_analysis.py`: top companies by growth and revenue (company replaces product).
- `weekly_analysis.py`: state-level geographic analysis (no week field exists).
- `monthly_analysis.py`: growth bands and years-on-list analysis (no calendar date exists).
- `visualization.py`: creates charts.

## Outputs
Generated CSV reports are saved in `output/reports/` and PNG charts in `output/visualizations/`.

## Interpretation note
Revenue is treated as the reported company revenue field in the source dataset. Growth is treated as the reported growth percentage. This is a company ranking dataset, not order-level retail sales data, so time-series sales analysis is not possible.
