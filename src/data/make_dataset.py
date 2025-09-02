import os
import pandas as pd
from typing import Dict

# Select which data source to use: "sample", "singapore", "worldbank_notices", "prozorro"
DATA_SOURCE = os.environ.get("DATA_SOURCE", "sample")

# Map your raw schema to the model schema.
# REQUIRED FIELDS for downstream steps:
#   tender_id, supplier_name, category, description, contract_value, country, notice_date, award_date,
#   kpi_on_time_rate, kpi_defect_rate, lead_time_days, amendments_count, complaints_count, cancelled, delayed_days, red_flags_count, risk_label
COLUMN_MAPS: Dict[str, Dict[str, str]] = {
    "sample": {
        "tender_id": "tender_id",
        "supplier_name": "supplier_name",
        "category": "category",
        "description": "description",
        "contract_value": "contract_value",
        "country": "country",
        "notice_date": "notice_date",
        "award_date": "award_date",
        "kpi_on_time_rate": "kpi_on_time_rate",
        "kpi_defect_rate": "kpi_defect_rate",
        "lead_time_days": "lead_time_days",
        "amendments_count": "amendments_count",
        "complaints_count": "complaints_count",
        "cancelled": "cancelled",
        "delayed_days": "delayed_days",
        "red_flags_count": "red_flags_count",
        "risk_label": "risk_label"
    },
    # Examples: adjust to your CSV columns when using public data.
    "singapore": {
        # "tender_id": "tender_no", "supplier_name": "awarded_tenderer", "description": "tender_description", ...
    },
    "worldbank_notices": {
        # no suppliers in notices — use for supplier matching corpus; join later with awards if available
    },
    "prozorro": {
        # "tender_id": "id", "supplier_name": "awards.suppliers.name", "description": "tender.description", ...
    },
}

def load_raw_df(data_dir: str) -> pd.DataFrame:
    if DATA_SOURCE == "sample":
        path = os.path.join(data_dir, "sample", "sample_procurement.csv")
        return pd.read_csv(path)
    else:
        # Look for first CSV under data/raw
        raw_dir = os.path.join(data_dir, "raw")
        csvs = [os.path.join(raw_dir, f) for f in os.listdir(raw_dir) if f.endswith(".csv")]
        if not csvs:
            raise FileNotFoundError("Place your raw CSV in data/raw/ and update COLUMN_MAPS for your DATA_SOURCE.")
        return pd.read_csv(csvs[0])

def clean_and_standardize(df: pd.DataFrame) -> pd.DataFrame:
    # Trim strings
    for col in ["supplier_name", "category", "description", "country"]:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
    # Parse dates
    for dcol in ["notice_date", "award_date"]:
        if dcol in df.columns:
            df[dcol] = pd.to_datetime(df[dcol], errors="coerce")
    # Numeric coercions
    num_cols = ["contract_value","kpi_on_time_rate","kpi_defect_rate","lead_time_days","amendments_count","complaints_count","delayed_days","red_flags_count"]
    for nc in num_cols:
        if nc in df.columns:
            df[nc] = pd.to_numeric(df[nc], errors="coerce")
    # Cancelled to int
    if "cancelled" in df.columns:
        df["cancelled"] = df["cancelled"].astype(int)
    # Drop duplicates
    if "tender_id" in df.columns:
        df = df.drop_duplicates("tender_id")
    return df

def ensure_columns(df: pd.DataFrame) -> pd.DataFrame:
    required = COLUMN_MAPS.get(DATA_SOURCE, COLUMN_MAPS["sample"])
    # If mapping defined, rename columns; else assume already aligned
    if required:
        # Only rename if mapping values exist
        inverse_map = {v:k for k,v in required.items() if v in df.columns}
        if inverse_map:
            df = df.rename(columns={required[k]:k for k in inverse_map.keys()})
    # Fill any missing required columns with defaults
    cols = list(COLUMN_MAPS["sample"].keys())
    for c in cols:
        if c not in df.columns:
            df[c] = None
    return df[cols]

def risk_rules(row) -> int:
    rules = [
        (row.get("kpi_on_time_rate", 1) is not None and row.get("kpi_on_time_rate", 1) < 0.8),
        (row.get("kpi_defect_rate", 0) is not None and row.get("kpi_defect_rate", 0) > 0.06),
        row.get("cancelled", 0) == 1,
        (row.get("delayed_days", 0) is not None and row.get("delayed_days", 0) > 14),
        (row.get("red_flags_count", 0) is not None and row.get("red_flags_count", 0) >= 2),
    ]
    return int(any(rules))

def build_processed(data_dir: str = "data") -> pd.DataFrame:
    df = load_raw_df(data_dir)
    df = clean_and_standardize(df)
    df = ensure_columns(df)
    # If risk_label missing, compute
    if "risk_label" not in df.columns or df["risk_label"].isna().all():
        df["risk_label"] = df.apply(risk_rules, axis=1)
    # Save
    out_path = os.path.join(data_dir, "processed", "procurement_clean.csv")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df.to_csv(out_path, index=False)
    return df

if __name__ == "__main__":
    build_processed("data")
