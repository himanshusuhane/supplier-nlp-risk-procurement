# Project Report: ML + NLP for Supplier Selection & Risk Evaluation
\n## 5. Analysis
\n### 5.1 Data cleaning
\n- Standardized strings, parsed dates, coerced numeric types, deduplicated by `tender_id`.
\n- Derived `risk_label` from delivery/quality/cancellation/red‑flags when missing.
\n### 5.2 Exploratory Data Analysis (EDA) with interpretations
\n#### Spend by Category
\n![Spend by Category](reports/figures/spend_by_category.png)
\n**Insight:** Most spend is concentrated in a few categories; consider category-specific risk controls.
\n#### On-time Delivery Distribution
\n![On-time Delivery Distribution](reports/figures/on_time_distribution.png)
\n**Insight:** On-time delivery varies; contracts below 0.8 strongly correlate with higher risk labels.
\n#### Risk Rate by Category
\n![Risk Rate by Category](reports/figures/risk_by_category.png)
\n**Insight:** Certain categories show higher risk rates; target assurance on top 2–3 categories.
\n#### Lead Time vs Contract Value
\n![Lead Time vs Contract Value](reports/figures/leadtime_vs_value.png)
\n**Insight:** Weak monotonic relation—large contracts do not always imply longer lead times.
\n### 5.3 Modeling results & interpretations
\n**Risk model performance (Logistic Regression over TF‑IDF + structured features):**
\n```
ROC-AUC: 0.941
              precision    recall  f1-score   support

           0       0.88      0.89      0.88        47
           1       0.88      0.85      0.86        41

    accuracy                           0.88        88
   macro avg       0.88      0.87      0.87        88
weighted avg       0.88      0.88      0.87        88

```
\n![ROC Curve](reports/figures/roc_curve.png)
\n**Insight:** Model separates risky vs non‑risky cases better than chance (AUC shown). Threshold can be tuned to risk appetite.
\n![Confusion Matrix](reports/figures/confusion_matrix.png)
\n**Insight:** Inspect false positives/negatives; adjust features or threshold to balance supplier exclusion vs risk exposure.
\n### 5.4 Supplier selection via NLP similarity
\nTop recommended suppliers for a sample IT tender (by text similarity):
\n
| Rank | Supplier | Similarity |
|---:|:---|---:|
\n| 1 | Supplier_056 | 0.437 |
\n| 2 | Supplier_066 | 0.434 |
\n| 3 | Supplier_038 | 0.344 |
\n| 4 | Supplier_098 | 0.282 |
\n| 5 | Supplier_018 | 0.269 |
\n| 6 | Supplier_045 | 0.264 |
\n| 7 | Supplier_083 | 0.254 |
\n| 8 | Supplier_044 | 0.210 |
\n| 9 | Supplier_034 | 0.202 |
\n| 10 | Supplier_039 | 0.181 |
\n**Insight:** Past-award descriptions provide a strong proxy of supplier capability; combine with risk scores for balanced selection.\
\n### 5.5 Actionable insights
\n- Focus due diligence on categories with **highest risk rates** (see *Risk Rate by Category*).
\n- Set a **gate**: suppliers with on‑time rate < 0.8 require remedial plan or conditional award.
\n- Use **text similarity** to create a *shortlist*; then **re-rank by risk probability** to avoid risky suppliers.
