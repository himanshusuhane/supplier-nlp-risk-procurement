import os
import pandas as pd

from src.data.make_dataset import build_processed
from src.visualization.plots import plot_category_value, plot_on_time_distribution, plot_risk_by_category, plot_value_vs_leadtime
from src.models.train_risk_model import train
from src.models.infer_supplier_match import recommend_suppliers
from src.reporting.write_report import write_markdown

def main():
    # 1) Build processed dataset
    df = build_processed("data")

    # 2) EDA figures
    figs = []
    path, insight = plot_category_value(df);            figs.append(("Spend by Category", path, insight))
    path, insight = plot_on_time_distribution(df);      figs.append(("On-time Delivery Distribution", path, insight))
    path, insight = plot_risk_by_category(df);          figs.append(("Risk Rate by Category", path, insight))
    path, insight = plot_value_vs_leadtime(df);         figs.append(("Lead Time vs Contract Value", path, insight))

    # 3) Train risk model (saves metrics + ROC/CM figs)
    _auc = train(df)

    # 4) Supplier recommendations for a sample tender
    tender_text = "cloud migration and cybersecurity operations for datacenter modernization with strict SLAs"
    _recs = recommend_suppliers(df, tender_text)

    # 5) Assemble report (figures + metrics + table snippets)
    write_markdown(figs)

if __name__ == "__main__":
    os.makedirs("reports/figures", exist_ok=True)
    os.makedirs("reports/tables", exist_ok=True)
    main()
    print("✅ Pipeline finished. See the reports/ folder.")
