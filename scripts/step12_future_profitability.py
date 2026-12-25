# STEP 12: Following-year profitability after insider selling
# Requires the cleaned Step 8 CSV and ORIGINAL Compustat Fundamentals Annual CSV.
# No file-selection dialog. Uses actual fiscal-period end dates, not calendar-year guesses.
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan

BASE = Path(r'C:\Users\ASUS\OneDrive\Desktop\FINAL_CLASS_PROJECT\FINAL_CLASS_PROJECT')
STEP8_DEFAULT = BASE / 'CORRECTED_ANALYSIS' / '02_Corrected_Cleaned_Analysis_Dataset.csv'
COMP_DEFAULT = Path(r'C:\Users\ASUS\Downloads\tmch7g8jcvgubiv2.csv')

def get_path(default, label):
    print(f'\n{label}\nDefault: {default}', flush=True)
    if default.is_file():
        print('Found default file.', flush=True)
        return default
    value = input('Paste complete CSV file path (including .csv): ').strip().strip('"').strip("'")
    path = Path(value)
    if not path.is_file():
        raise FileNotFoundError(f'File not found: {path}')
    return path

def gvkey(s):
    return s.astype('string').str.strip().str.lstrip('0').replace('', pd.NA)

def fe_model(df, variable):
    # Firm fixed effects + fiscal-year dummies, with firm-clustered SE.
    keep = df.loc[df.GVKEY.map(df.GVKEY.value_counts()).ge(2)].copy()
    Y = keep.FUTURE_ROA_CHANGE.astype(float)
    X = keep[[variable, 'CURRENT_ROA', 'LOG_PRE_ASSETS']].astype(float).copy()
    for yr in sorted(keep.FYEAR.unique())[1:]:
        X[f'FY_{yr}'] = (keep.FYEAR == yr).astype(float)
    Y = Y - Y.groupby(keep.GVKEY).transform('mean')
    X = X - X.groupby(keep.GVKEY).transform('mean')
    mod = sm.OLS(Y, X).fit(cov_type='cluster', cov_kwds={'groups': keep.GVKEY})
    return mod, keep

def extract(mod, term, label, n, firms):
    ci = mod.conf_int().loc[term]
    return dict(MODEL=label, PREDICTOR=term, N=int(n), FIRMS=int(firms),
                COEF=float(mod.params[term]), SE=float(mod.bse[term]),
                P_VALUE=float(mod.pvalues[term]), CI_LOW=float(ci.iloc[0]),
                CI_HIGH=float(ci.iloc[1]), R_SQUARED=float(mod.rsquared))

print('\nSTEP 12: FUTURE PROFITABILITY AFTER INSIDER SELLING', flush=True)
step8_path = get_path(STEP8_DEFAULT, 'STEP 8 corrected CLEANED dataset')
comp_path = get_path(COMP_DEFAULT, 'ORIGINAL Compustat Fundamentals Annual CSV (contains datadate, ni, at)')
out = step8_path.parent.parent / 'STEP_12_FUTURE_PROFITABILITY'
out.mkdir(parents=True, exist_ok=True)

print('\nLoading data...', flush=True)
d = pd.read_csv(step8_path, low_memory=False, dtype={'GVKEY': 'string'})
c = pd.read_csv(comp_path, low_memory=False, dtype={'gvkey': 'string'})
required8 = ['GVKEY','FISCAL_END','FYEAR','TOTAL_INSIDER_SALES',
             'NET_INCOME','TOTAL_ASSETS','POST_ROA','PRE_ROA','PRE_TOTAL_ASSETS']
requiredc = ['gvkey','datadate','ni','at','datafmt','indfmt','consol','curcd']
for name, frame, need in [('Step 8',d,required8),('Compustat',c,requiredc)]:
    missing = sorted(set(need) - set(frame.columns))
    if missing: raise ValueError(f'{name} missing columns: {missing}')
if 'EXCLUDED' in d.columns:
    d = d.loc[d.EXCLUDED.astype(str).str.strip().str.lower().isin(['false','0'])].copy()

d['GVKEY'] = gvkey(d.GVKEY)
c['gvkey'] = gvkey(c.gvkey)
d['FISCAL_END'] = pd.to_datetime(d.FISCAL_END, errors='coerce')
c['datadate'] = pd.to_datetime(c.datadate, errors='coerce')
for x in ['NET_INCOME','TOTAL_ASSETS','POST_ROA','PRE_ROA','PRE_TOTAL_ASSETS','TOTAL_INSIDER_SALES']:
    d[x] = pd.to_numeric(d[x],errors='coerce')
for x in ['ni','at']:
    c[x] = pd.to_numeric(c[x],errors='coerce')

# Keep exactly the standard industrial consolidated USD records used in Step 8.
c = c.loc[(c.datafmt=='STD') & (c.indfmt=='INDL') &
          (c.consol=='C') & (c.curcd=='USD')].copy()
if c.duplicated(['gvkey','datadate']).any():
    raise ValueError('Compustat has duplicate GVKEY + datadate after filters; audit before proceeding.')
if d.duplicated(['GVKEY','FISCAL_END']).any():
    raise ValueError('Step 8 has duplicate GVKEY + fiscal-end; audit before proceeding.')

# Find immediately NEXT actual Compustat fiscal year for each company.
c.sort_values(['gvkey','datadate'],inplace=True)
g = c.groupby('gvkey',sort=False)
c['NEXT_END'] = g.datadate.shift(-1)
c['NEXT_NI'] = g.ni.shift(-1)
c['NEXT_AT'] = g['at'].shift(-1)
merged = d.merge(c[['gvkey','datadate','ni','at','NEXT_END','NEXT_NI','NEXT_AT']],
                 left_on=['GVKEY','FISCAL_END'],right_on=['gvkey','datadate'],
                 how='left', validate='one_to_one', indicator=True)
if (merged['_merge']!='both').any():
    raise ValueError(f"{(merged['_merge']!='both').sum()} Step 8 fiscal periods could not be found in Compustat. STOP and audit.")
if not (np.isclose(merged.NET_INCOME,merged.ni,equal_nan=True).all() and
        np.isclose(merged.TOTAL_ASSETS,merged['at'],equal_nan=True).all()):
    raise ValueError('Step 8 annual NI/assets disagree with original Compustat. STOP and audit.')
print(f'Validated matches: {len(merged):,} of {len(d):,} corrected observations.',flush=True)

merged['DAYS_TO_NEXT'] = (merged.NEXT_END - merged.FISCAL_END).dt.days
# Require next period to be a genuine consecutive annual financial period.
annual = merged.DAYS_TO_NEXT.between(300,430)
valid_fin = merged.NEXT_NI.notna() & merged.NEXT_AT.gt(0)
merged['FUTURE_ROA'] = merged.NEXT_NI / merged.NEXT_AT
reasonable = merged.FUTURE_ROA.abs().le(1.0)
valid = annual & valid_fin & reasonable
sample = merged.loc[valid].copy()

# Selling-year (t) -> following-year (t+1) ROA. Not previous-year -> selling-year.
sample['CURRENT_ROA'] = sample.POST_ROA
sample['FUTURE_ROA_CHANGE'] = sample.FUTURE_ROA - sample.CURRENT_ROA
sample['LOG_SALES'] = np.log1p(sample.TOTAL_INSIDER_SALES)
sample['LOG_PRE_ASSETS'] = np.log(sample.PRE_TOTAL_ASSETS)
sample['SALES_TO_PRE_ASSETS'] = sample.TOTAL_INSIDER_SALES / (sample.PRE_TOTAL_ASSETS*1e6)
sample['LOG_SALES_TO_ASSETS'] = np.log1p(sample.SALES_TO_PRE_ASSETS)
sample['FYEAR'] = pd.to_numeric(sample.FYEAR,errors='coerce')
needed = ['FUTURE_ROA_CHANGE','CURRENT_ROA','LOG_SALES','LOG_PRE_ASSETS','LOG_SALES_TO_ASSETS','FYEAR']
sample.replace([np.inf,-np.inf],np.nan,inplace=True)
sample.dropna(subset=needed,inplace=True)
sample['FYEAR'] = sample.FYEAR.astype(int)
if not len(sample): raise ValueError('No eligible following-year observations. Check date and financial filters.')

# Save the exact analysis dataset with future fiscal period end and ROA.
columns = ['GVKEY','COMPANY_NAME','FYEAR','FISCAL_END','NEXT_END','FIRST_SALE_DATE','LAST_SALE_DATE',
           'TOTAL_INSIDER_SALES','CURRENT_ROA','FUTURE_ROA','FUTURE_ROA_CHANGE',
           'PRE_ROA','PRE_TOTAL_ASSETS','LOG_SALES','LOG_PRE_ASSETS','LOG_SALES_TO_ASSETS']
sample[[x for x in columns if x in sample]].to_csv(out/'01_Future_Profitability_Analysis_Data.csv', index=False)

# Main model and size-adjusted model: pooled OLS + firm and year FE.
results = []
for predictor, label in [('LOG_SALES','DOLLAR_SALES'),('LOG_SALES_TO_ASSETS','SIZE_ADJUSTED_SALES')]:
    formula = f'FUTURE_ROA_CHANGE ~ {predictor} + CURRENT_ROA + LOG_PRE_ASSETS + C(FYEAR)'
    pooled = smf.ols(formula,data=sample).fit(cov_type='cluster',cov_kwds={'groups':sample.GVKEY})
    fe,sub = fe_model(sample,predictor)
    results.append(extract(pooled,predictor,f'{label}_POOLED',len(sample),sample.GVKEY.nunique()))
    results.append(extract(fe,predictor,f'{label}_FIRM_YEAR_FE',len(sub),sub.GVKEY.nunique()))
    print(f'\n{label}: Pooled coef={pooled.params[predictor]:.7f}, p={pooled.pvalues[predictor]:.5g}; '
          f'firm FE coef={fe.params[predictor]:.7f}, p={fe.pvalues[predictor]:.5g}',flush=True)
    if predictor=='LOG_SALES':
        bp = het_breuschpagan(pooled.resid,pooled.model.exog)
        (out/'04_Main_Model_Diagnostics.txt').write_text(
            f'Breusch-Pagan pooled model: LM={bp[0]:.5f}, p={bp[1]:.9g}\n'
            'Firm-clustered SE used in both pooled and FE regressions.\n',encoding='utf-8')

pd.DataFrame(results).to_csv(out/'02_Future_Regression_Results.csv',index=False)
summary = {
 'STEP8_N':len(d), 'STEP8_FIRMS':d.GVKEY.nunique(),
 'NO_NEXT_ANNUAL_PERIOD':int(merged.NEXT_END.isna().sum()),
 'NONCONSECUTIVE_ANNUAL_PERIOD':int((merged.NEXT_END.notna() & ~annual).sum()),
 'INVALID_NEXT_FINANCIAL_VALUES':int((annual & ~valid_fin).sum()),
 'FUTURE_ROA_ABOVE_100PCT':int((annual & valid_fin & ~reasonable).sum()),
 'FUTURE_FINAL_N':len(sample), 'FUTURE_FINAL_FIRMS':sample.GVKEY.nunique(),
 'FUTURE_MEDIAN_CHANGE_PP':sample.FUTURE_ROA_CHANGE.median()*100,
 'FUTURE_DECLINING_PERCENT':sample.FUTURE_ROA_CHANGE.lt(0).mean()*100
}
pd.DataFrame([summary]).to_csv(out/'03_Future_Sample_Summary.csv',index=False)

print('\n'+'='*56)
print('STEP 12 COMPLETED')
print('Selling FY (t) ROA versus the NEXT fiscal year (t+1) ROA')
print(f'Final future-year sample: {len(sample):,} firm-years; {sample.GVKEY.nunique():,} companies')
print(f'Median future ROA change: {sample.FUTURE_ROA_CHANGE.median()*100:.5f} percentage points')
print(f'ROA decline in following year: {sample.FUTURE_ROA_CHANGE.lt(0).mean()*100:.2f}%')
print(f'\nSaved 4 output files to:\n{out}')
print('Share 02_Future_Regression_Results.csv and 03_Future_Sample_Summary.csv with ChatGPT.')