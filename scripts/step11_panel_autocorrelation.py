"""Wooldridge-Drukker first-difference test for serial correlation in panel data.

Uses same dependent variable and main predictors as insider-selling company/year FE model.
Read input from selected CSV so script can run in PyCharm on Windows or Mac.
Requires: pandas, numpy, statsmodels, scipy.
"""
from pathlib import Path
import tkinter as tk
from tkinter import filedialog

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import f

root = tk.Tk()
root.withdraw()
chosen = filedialog.askopenfilename(
    title="Select 02_Corrected_Cleaned_Analysis_Dataset.csv",
    filetypes=[("CSV files", "*.csv")],
)
root.destroy()
if not chosen:
    raise SystemExit("No CSV file selected.")

d = pd.read_csv(chosen)
required = {'GVKEY', 'FYEAR', 'TOTAL_INSIDER_SALES', 'PRE_ROA', 'PRE_TOTAL_ASSETS', 'CHANGE_IN_ROA'}
missing = required - set(d.columns)
if missing:
    raise ValueError(f"Selected CSV lacks required columns: {sorted(missing)}")
if 'EXCLUDED' in d.columns:
    d = d.loc[d['EXCLUDED'].astype(str).str.lower().eq('false')].copy()
for c in required - {'GVKEY'}:
    d[c] = pd.to_numeric(d[c], errors='coerce')
d = d.dropna(subset=list(required))
d = d.loc[(d['TOTAL_INSIDER_SALES'] >= 0) & (d['PRE_TOTAL_ASSETS'] > 0)].copy()
d['FYEAR'] = d['FYEAR'].astype(int)
if d.duplicated(['GVKEY', 'FYEAR']).any():
    raise ValueError('Duplicate company and fiscal-year combinations; check selected dataset.')
d['LOG_SALES'] = np.log1p(d['TOTAL_INSIDER_SALES'])
d['LOG_PRE_ASSETS'] = np.log(d['PRE_TOTAL_ASSETS'])
d = d.sort_values(['GVKEY', 'FYEAR']).copy()

# First-difference the two-way FE model, requiring consecutive fiscal years.
cols = ['CHANGE_IN_ROA', 'LOG_SALES', 'PRE_ROA', 'LOG_PRE_ASSETS']
g = d.groupby('GVKEY', sort=False)
d['LAG_FYEAR'] = g['FYEAR'].shift(1)
for col in cols:
    d['D_' + col] = g[col].diff()
fd = d.loc[d['FYEAR'] == d['LAG_FYEAR'] + 1].copy()
if len(fd) == 0:
    raise ValueError('No consecutive firm-years available for the test.')

# Differencing removes company effects. C(FYEAR) controls for changes in year effects.
fd_fit = smf.ols(
    'D_CHANGE_IN_ROA ~ D_LOG_SALES + D_PRE_ROA + D_LOG_PRE_ASSETS + C(FYEAR)',
    data=fd,
).fit()
fd['FD_RESID'] = fd_fit.resid
fg = fd.groupby('GVKEY', sort=False)
fd['LAG_FD_RESID'] = fg['FD_RESID'].shift(1)
fd['LAG_FD_FYEAR'] = fg['FYEAR'].shift(1)
aux = fd.loc[fd['FYEAR'] == fd['LAG_FD_FYEAR'] + 1].copy()
if len(aux) == 0:
    raise ValueError('No sequences of 3 consecutive fiscal years are available.')

# Under H0 no serial correlation in the original level errors, rho = -0.5.
# This is NOT the same as testing rho = 0.
model = sm.OLS(aux['FD_RESID'], sm.add_constant(aux['LAG_FD_RESID'])).fit(
    cov_type='cluster', cov_kwds={'groups': aux['GVKEY']}
)
rho = float(model.params['LAG_FD_RESID'])
se = float(model.bse['LAG_FD_RESID'])
F_stat = float(((rho + 0.5) / se)**2)
num_firms = int(aux['GVKEY'].nunique())
p_value = float(f.sf(F_stat, 1, num_firms - 1))

print('\nWOOLDRIDGE–DRUKKER PANEL SERIAL CORRELATION TEST')
print('-------------------------------------------------')
print(f'Original company-years: {len(d):,}')
print(f'Consecutive-year first-difference rows: {len(fd):,}')
print(f'Test rows (3-year sequences): {len(aux):,}')
print(f'Companies in test: {num_firms:,}')
print('H0: No first-order serial correlation in the level model errors (rho = -0.5).')
print(f'Estimated differenced-residual lag coefficient: {rho:.6f}')
print(f'Company-clustered SE: {se:.6f}')
print(f'F(1, {num_firms - 1}) = {F_stat:.4f}')
print(f'p-value = {p_value:.6g}')
if p_value < 0.05:
    print('Decision (alpha=0.05): Reject H0; evidence of first-order serial correlation.')
else:
    print('Decision (alpha=0.05): Do not reject H0; insufficient evidence of serial correlation.')
print('Firm-clustered standard errors in the main regressions remain appropriate for within-firm dependence.')

out = Path(chosen).with_name('Wooldridge_Serial_Correlation_Test_Result.txt')
out.write_text(
    f'Wooldridge-Drukker panel autocorrelation test\n'
    f'Original N={len(d)}; FD N={len(fd)}; test N={len(aux)}; companies={num_firms}\n'
    f'H0: rho=-0.5 (no first-order autocorrelation in levels errors)\n'
    f'rho={rho:.9f}; cluster SE={se:.9f}; F(1,{num_firms-1})={F_stat:.6f}; p={p_value:.9g}\n',
    encoding='utf-8'
)
print(f'Results saved to: {out}')