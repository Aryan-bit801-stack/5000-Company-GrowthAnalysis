from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def _save_bar(labels, values, title, xlabel, ylabel, path, rotate=45):
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(labels, values)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis="x", labelrotation=rotate)
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)

def create_visualizations(df, output_dir):
    """Generate charts using the columns actually present in this dataset."""
    output_dir = Path(output_dir)
    industry = (df.groupby("industry")["revenue"].sum()
                .sort_values(ascending=False).head(12))
    _save_bar(industry.index.astype(str), industry.values,
              "Top Industries by Total Revenue", "Industry", "Revenue (USD)",
              output_dir / "revenue_by_industry.png")

    states = (df.groupby("state_l")["company"].nunique()
              .sort_values(ascending=False).head(12))
    _save_bar(states.index.astype(str), states.values,
              "Top States by Company Count", "State", "Number of companies",
              output_dir / "companies_by_state.png")

    top = df.nlargest(10, "growth").sort_values("growth")
    _save_bar(top["company"].astype(str), top["growth"],
              "Top 10 Companies by Growth", "Company", "Growth (%)",
              output_dir / "top_companies_by_growth.png")

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.scatter(df["workers"], df["revenue"], alpha=0.45)
    ax.set_title("Company Workforce vs Revenue")
    ax.set_xlabel("Workers")
    ax.set_ylabel("Revenue (USD)")
    fig.tight_layout()
    fig.savefig(output_dir / "workers_vs_revenue.png", dpi=160)
    plt.close(fig)
    print("\n[Visualizations] Four charts generated.")
