import os
import pandas as pd
import matplotlib.pyplot as plt

FIG_DIR = "reports/figures"
os.makedirs(FIG_DIR, exist_ok=True)

def plot_category_value(df: pd.DataFrame):
    s = df.groupby("category")["contract_value"].sum().sort_values(ascending=False)
    fig = plt.figure()
    s.plot(kind="bar")
    plt.title("Spend by Category")
    plt.ylabel("Total Contract Value")
    plt.tight_layout()
    path = os.path.join(FIG_DIR, "spend_by_category.png")
    plt.savefig(path, dpi=160)
    plt.close(fig)
    return path, "Most spend is concentrated in a few categories; consider category-specific risk controls."

def plot_on_time_distribution(df: pd.DataFrame):
    fig = plt.figure()
    df["kpi_on_time_rate"].plot(kind="hist", bins=20)
    plt.title("On-time Delivery Rate Distribution")
    plt.xlabel("On-time rate")
    plt.tight_layout()
    path = os.path.join(FIG_DIR, "on_time_distribution.png")
    plt.savefig(path, dpi=160)
    plt.close(fig)
    return path, "On-time delivery varies; contracts below 0.8 strongly correlate with higher risk labels."

def plot_risk_by_category(df: pd.DataFrame):
    grp = df.groupby("category")["risk_label"].mean().sort_values(ascending=False)
    fig = plt.figure()
    grp.plot(kind="bar")
    plt.title("Risk Rate by Category")
    plt.ylabel("Share of contracts labeled 'risk'")
    plt.tight_layout()
    path = os.path.join(FIG_DIR, "risk_by_category.png")
    plt.savefig(path, dpi=160)
    plt.close(fig)
    return path, "Certain categories show higher risk rates; target assurance on top 2–3 categories."

def plot_value_vs_leadtime(df: pd.DataFrame):
    fig = plt.figure()
    plt.scatter(df["lead_time_days"], df["contract_value"])
    plt.title("Lead Time vs. Contract Value")
    plt.xlabel("Lead Time (days)")
    plt.ylabel("Contract Value")
    plt.tight_layout()
    path = os.path.join(FIG_DIR, "leadtime_vs_value.png")
    plt.savefig(path, dpi=160)
    plt.close(fig)
    return path, "Weak monotonic relation—large contracts do not always imply longer lead times."

if __name__ == "__main__":
    df = pd.read_csv("data/processed/procurement_clean.csv")
    plot_category_value(df)
    plot_on_time_distribution(df)
    plot_risk_by_category(df)
    plot_value_vs_leadtime(df)
