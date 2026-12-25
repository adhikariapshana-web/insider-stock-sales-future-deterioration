# Insider Stock Sales and Future Corporate Financial Deterioration

Accounting analytics research project by **Apshana Adhikari**, University of South Dakota (ACCT 732, 2026).

## Research question

Are larger disclosed insider-stock sales associated with a subsequent decline in company profitability?

This study links U.S. Securities and Exchange Commission (SEC) insider-transaction data for 2015–2024 to Compustat Fundamentals Annual. Insider sales are assigned using **actual fiscal-period-end dates**. The primary dependent variable is **ROA in the subsequent fiscal year minus ROA in the selling fiscal year**, where ROA equals annual net income divided by same-year total assets.

## Reported results

The corrected selling-year panel includes **26,967 company-fiscal-year observations across 5,400 companies**. The future-profitability sample includes **25,147 observations across 4,976 companies**. In the future-outcome models, larger log-dollar insider sales have a positive coefficient in the firm-and-year fixed-effects specification (β = **0.002819**, *p* < .001); asset-scaled sales are not statistically significant (β = **0.007035**, *p* = .323). These are associations rather than causal or out-of-sample prediction results. See the [final report](report/Final_Apshana_Adhikari_Insider_Stock_Sales.docx) for the complete study.

## Contents

- [`report/Final_Apshana_Adhikari_Insider_Stock_Sales.docx`](report/Final_Apshana_Adhikari_Insider_Stock_Sales.docx) — final author-supplied Word report, with original formatting, tables and figures preserved. This is the authoritative version.
- [`report/manuscript_text.md`](report/manuscript_text.md) — earlier text-only manuscript extract, retained for reference; the final Word report supersedes it.
- [`scripts/step12_future_profitability.py`](scripts/step12_future_profitability.py) — future-year outcome construction and regressions using the cleaned Step 8 panel and original annual Compustat export.
- [`scripts/step11_panel_autocorrelation.py`](scripts/step11_panel_autocorrelation.py) — supplementary panel serial-correlation diagnostic.
- [`scripts/verify_sec_form4_transactions.py`](scripts/verify_sec_form4_transactions.py) — targeted SEC Form 4 source-verification utility.
- [`data/README.md`](data/README.md) — required input descriptions and data-access constraints.
- [`results/README.md`](results/README.md) — reported aggregate outcomes and reproducibility notes.

**Scope of this repository:** These are the final report and Python scripts available in the associated research records. Source files for earlier processing Steps 2 and 7–10, and the user's full PyCharm project, were not available to import here. They must be added separately for an end-to-end reproducible pipeline. No missing steps have been recreated or claimed to exist.

## Set up

Python 3.10+ recommended:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

To reproduce the future-year analysis, obtain the cleaned Step 8 panel (`02_Corrected_Cleaned_Analysis_Dataset.csv`) and appropriately licensed Compustat Fundamentals Annual CSV, then run:

```bash
python scripts/step12_future_profitability.py
```

If its default paths do not exist on your machine, the script prompts for complete input filenames. The script writes results to `STEP_12_FUTURE_PROFITABILITY` alongside the project inputs. The Step 11 diagnostic prompts for the corrected panel through a graphical file selector.

## Data sharing and limitations

The raw and intermediate SEC/Compustat extracts and company-link files are **not committed**. Compustat and certain linked research data can be restricted by institutional licenses; do not distribute them without permission. Data and code may contain local file paths; update paths before running on another computer. The analysis includes selling company-years only, does not construct abnormal selling relative to historical insider holdings, and is not limited to U.S.-domiciled nonfinancial issuers. Consult the paper for screening details and limitations.

## Citation and methodology

Please cite the SEC insider transactions data sets and S&P Global Market Intelligence Compustat source, along with academic references provided in the manuscript. The project uses firm-clustered standard errors and firm/year fixed effects; **not** industry fixed effects claimed by the instructor template's illustrative note.