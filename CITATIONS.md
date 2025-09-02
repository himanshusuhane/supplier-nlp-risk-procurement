# Data Sources & Methodology References

Use any of the following public datasets in `data/raw/` (see `README.md` to map columns):

1. **World Bank – Procurement Notices** (tender texts, Socrata feed & Kaggle mirror).  
   - Kaggle page: https://www.kaggle.com/datasets/theworldbank/procurement-notices

2. **World Bank – Major Contract Awards** (awarded suppliers).  
   - Kaggle page: https://www.kaggle.com/datasets/theworldbank/major-contract-awards

3. **Singapore Government – Government Procurement Dataset (2015–2021)** (awarded tenders incl. supplier names).  
   - Kaggle page: https://www.kaggle.com/datasets/shivamb/government-procurement-dataset

4. **ProZorro – Ukrainian public procurement** (tenders & suppliers) and **risk indicator tooling**.  
   - Kaggle page: https://www.kaggle.com/oleksastepaniuk/prozorro-public-procurement-dataset  
   - Risks API: https://github.com/ProzorroUKR/prozorro-risks

5. **Contracts Finder (UK)** — OCDS exports; awarded contracts & notices.  
   - Portal: https://www.contractsfinder.service.gov.uk/  
   - OCDS registry entry: https://data.open-contracting.org/en/publication/128/

### Risk Indicator Methodology (Red Flags)

- **Open Contracting Partnership** — Red flags in public procurement: a guide to using data to detect and mitigate risks.  
  - https://www.open-contracting.org/resources/red-flags-in-public-procurement-a-guide-to-using-data-to-detect-and-mitigate-risks/  
- **Indicators to diagnose procurement performance** — market efficiency, integrity, competition, etc.  
  - https://www.open-contracting.org/resources/indicators-to-diagnose-the-performance-of-a-procurement-market/

> In this template, `risk_label` is derived from delivery/quality/cancellation/flags where available. When using public data, adapt `risk_rules()` in `make_dataset.py` to match your chosen source.
