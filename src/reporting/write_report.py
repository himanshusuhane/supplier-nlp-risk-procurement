import os
import pandas as pd

REPORT_PATH = "reports/report.md"

def write_markdown(figures_insights):
    lines = []
    lines.append("# Project Report: ML + NLP for Supplier Selection & Risk Evaluation\n")
    lines.append("## 5. Analysis\n")

    # A) Data cleaning
    lines.append("### 5.1 Data cleaning\n")
    lines.append("- Standardized strings, parsed dates, coerced numeric types, deduplicated by `tender_id`.\n")
    lines.append("- Derived `risk_label` from delivery/quality/cancellation/red‑flags when missing.\n")

    # B) EDA results with interpretations
    lines.append("### 5.2 Exploratory Data Analysis (EDA) with interpretations\n")
    for (title, path, insight) in figures_insights:
        lines.append(f"#### {title}\n")
        lines.append(f"![{title}]({path})\n")
        lines.append(f"**Insight:** {insight}\n")

    # C) Modeling overview
    # Insert metrics if available
    metrics_path = "reports/tables/risk_metrics.txt"
    lines.append("### 5.3 Modeling results & interpretations\n")
    if os.path.exists(metrics_path):
        with open(metrics_path, "r") as f:
            metrics_text = f.read()
        lines.append("**Risk model performance (Logistic Regression over TF‑IDF + structured features):**\n")
        lines.append("```\n" + metrics_text + "\n```\n")
    else:
        lines.append("Metrics file not found (run modeling step).\n")
    # Insert ROC/CM figures
    if os.path.exists("reports/figures/roc_curve.png"):
        lines.append("![ROC Curve](reports/figures/roc_curve.png)\n")
        lines.append("**Insight:** Model separates risky vs non‑risky cases better than chance (AUC shown). Threshold can be tuned to risk appetite.\n")
    if os.path.exists("reports/figures/confusion_matrix.png"):
        lines.append("![Confusion Matrix](reports/figures/confusion_matrix.png)\n")
        lines.append("**Insight:** Inspect false positives/negatives; adjust features or threshold to balance supplier exclusion vs risk exposure.\n")

    # D) Supplier matching
    recs_path = "reports/tables/supplier_recommendations.csv"
    lines.append("### 5.4 Supplier selection via NLP similarity\n")
    if os.path.exists(recs_path):
        lines.append("Top recommended suppliers for a sample IT tender (by text similarity):\n")
        lines.append("\n| Rank | Supplier | Similarity |\n|---:|:---|---:|\n")
        import csv
        with open(recs_path, "r") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader, start=1):
                if i > 10: break
                lines.append(f"| {i} | {row['supplier_name']} | {float(row['similarity']):.3f} |\n")
        lines.append("**Insight:** Past-award descriptions provide a strong proxy of supplier capability; combine with risk scores for balanced selection.\\\n")
    else:
        lines.append("Run `infer_supplier_match.py` to generate recommendations.\n")

    # E) Actionable procurement insights
    lines.append("### 5.5 Actionable insights\n")
    lines.append("- Focus due diligence on categories with **highest risk rates** (see *Risk Rate by Category*).\n")
    lines.append("- Set a **gate**: suppliers with on‑time rate < 0.8 require remedial plan or conditional award.\n")
    lines.append("- Use **text similarity** to create a *shortlist*; then **re-rank by risk probability** to avoid risky suppliers.\n")

    with open(REPORT_PATH, "w") as f:
        f.write("\\n".join(lines))

if __name__ == "__main__":
    figures_insights = []
    # placeholder; run from run_all.py
    write_markdown(figures_insights)
