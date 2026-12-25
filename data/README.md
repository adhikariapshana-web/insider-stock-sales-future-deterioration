# Data inputs (not redistributed)

Input files are intentionally omitted from GitHub.

- `02_Corrected_Cleaned_Analysis_Dataset.csv`: cleaned firm-fiscal-year panel produced in Step 8 of the original local workflow. Expected fields include `GVKEY`, `FISCAL_END`, `FYEAR`, `TOTAL_INSIDER_SALES`, `NET_INCOME`, `TOTAL_ASSETS`, `POST_ROA`, `PRE_ROA`, and `PRE_TOTAL_ASSETS`.
- Compustat Fundamentals Annual export (original filename: `tmch7g8jcvgubiv2.csv`): required fields include `gvkey`, `datadate`, `ni`, `at`, `datafmt`, `indfmt`, `consol`, `curcd`. Requires authorized institutional access.
- SEC Form 3/4/5 quarterly datasets covering 2015–2024 and company CIK-to-GVKEY linking records: used in preceding cleaning and alignment stages, not provided here.

Avoid committing proprietary datasets, identifying transaction-level extracts, credentials, or private file-path information. The full preprocessing pipeline (Steps 2, 7–10) has not been imported into this repository.
