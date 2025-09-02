# Supplier Selection & Risk Evaluation with ML + NLP

This repository demonstrates **how machine learning and natural language processing (NLP) can be combined to improve supplier selection and risk evaluation in procurement**.

It includes:
- End‑to‑end pipeline: **data cleaning → EDA → modeling (risk scoring) → supplier recommendation**.
- **NLP** over tender/contract descriptions (TF‑IDF by default; plug‑in for embeddings).
- **Clear, insight-focused visuals** (each chart/table highlights at least one key takeaway).
- A **reproducible demo** using synthetic sample data (no external downloads required).
- Instructions to **swap in public datasets** (World Bank Procurement Notices, ProZorro, Singapore Govt Contracts, etc.).

> 📌 If you use this as a template for your organization/class, replace `data/sample/` with your data or the public sources listed in **CITATIONS.md**.

---

## Quickstart

### 1) Environment
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2) Run the pipeline
```bash
# Build cleaned dataset + features + figures + report (uses synthetic data by default)
python src/run_all.py
```

Outputs go to `reports/` (figures, tables, and a Markdown report).

---

## Project Structure

```
supplier-nlp-risk-procurement/
├─ data/
│  ├─ raw/                        # place downloaded raw CSVs here
│  ├─ interim/
│  ├─ processed/
│  └─ sample/                     # synthetic demo dataset (included)
├─ notebooks/
│  └─ 00_explore_sample.ipynb     # optional, for ad-hoc exploration
├─ reports/
│  ├─ figures/
│  ├─ tables/
│  └─ report.md
├─ src/
│  ├─ data/
│  │  └─ make_dataset.py
│  ├─ features/
│  │  └─ build_features.py
│  ├─ models/
│  │  ├─ train_risk_model.py
│  │  └─ infer_supplier_match.py
│  ├─ visualization/
│  │  └─ plots.py
│  ├─ reporting/
│  │  └─ write_report.py
│  └─ run_all.py
├─ CITATIONS.md
├─ requirements.txt
└─ LICENSE
```

---

## How ML + NLP are combined

- **Supplier selection (matching)**: We aggregate each supplier’s historical descriptions into a profile and compute **text similarity** to a new tender’s description. Default: TF‑IDF + cosine similarity. Optional: plug in sentence-transformers.
- **Risk evaluation**: We train a classifier (Logistic Regression by default) on engineered **structured features + NLP features** to predict a **`risk_label`** (e.g., late delivery, defects, cancellations, red-flag indicators).

---

## Using Public Data (swap into `data/raw/`)

You can replace the synthetic sample with **public datasets**. See **CITATIONS.md** for sources and schemas. A few suggested sources:

- World Bank **Procurement Notices** (text-rich tenders).
- World Bank **Major Contract Awards** (awarded suppliers & values).
- Singapore **Government Procurement** (awarded tenders with supplier names).
- **ProZorro** (Ukraine) public procurement + risk indicators tooling.
- Open Contracting **red-flag** guidance for risk-indicator engineering.

**How to point the pipeline to real data**  
- Place CSVs into `data/raw/` and set `DATA_SOURCE` in `src/data/make_dataset.py` to one of: `"sample"`, `"singapore"`, `"worldbank_notices"`, `"prozorro"`.  
- Map columns in `COLUMN_MAPS` inside `make_dataset.py`. The default includes sensible examples; adjust per your files.  
- Re-run `python src/run_all.py`.

---

## Figures & Interpretations

Each figure/table is saved under `reports/` **with an insight caption** (e.g., “On-time delivery is the strongest driver of risk”). The report consolidates these into a clean narrative.

---

## Reproducibility

- Set a random seed in `src/run_all.py` for consistent splits.
- `requirements.txt` pins minimal versions of scikit-learn, pandas, matplotlib, and nltk.

---

## License

MIT — see `LICENSE`.
