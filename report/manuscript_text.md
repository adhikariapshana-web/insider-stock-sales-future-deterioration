# Insider Stock Sales and Future Corporate Financial Deterioration

> Text-only archival extract of the final manuscript. The original Word document includes fully formatted tables, figures, pagination, and APA layout; those visual elements are not represented faithfully in this extract. Use the original .docx for publication/submission.
































INSIDER STOCK SALES AND FUTURE CORPORATE FINANCIAL DETERIORATION

1



INSIDER STOCK SALES AND FUTURE CORPORATE FINANCIAL DETERIORATION
Apshana Adhikari
University of South Dakota
December 2026
Abstract
This study examines whether insider stock sales predict future corporate financial deterioration using SEC records (2015–2024) and Compustat data. The analysis includes 25,147 company-fiscal-year observations from 4,976 firms. Profitability is measured using changes in return on assets (ROA) between the selling year and the following year. Pooled regressions and company fixed-effects models are employed with company-clustered standard errors. Results show a significant positive association between dollar sales and future ROA changes, contrary to the hypothesis. However, size-adjusted selling is statistically insignificant. Overall, the findings do not support the hypothesis that greater insider selling predicts subsequent financial deterioration.

STATEMENT ON THE USE OF LARGE LANGUAGE MODELS (LLMS): ChatGPT was used as a supporting tool for code generation, debugging, troubleshooting technical issues, and assisting with report writing. It was also used to improve grammar, sentence structure, clarity, and readability. The author developed the research ideas, organized the project, datasets, and code, provided instructions and prompts, and made the final research and methodological decisions.  AI-generated suggestions can contain errors, omissions, and biases; the author reviewed the final report and takes responsibility for its content.

I. INTRODUCTION
When a corporate executive sells a substantial amount of company stock, the transaction often raises questions about the firm's financial prospects. Investors may wonder whether the executive expects weaker earnings, declining profitability, or other unfavorable developments. This concern arises because corporate insiders, including chief executive officers, chief financial officers, and directors, generally have greater access to information about their companies than outside shareholders. Through filings with the U.S. Securities and Exchange Commission (SEC), investors can observe reported insider transactions and assess their possible implications. However, interpreting such disclosures is not straightforward. Executives may sell shares to diversify their wealth, meet personal financial obligations, or execute predetermined trading plans, even when their companies remain financially healthy.
The distinction between informative and routine selling is important in accounting and financial analysis. Corporate financial statements summarize operating activities and financial outcomes, but information about a company's performance develops continuously between reporting periods. Managers may observe changes in customer demand, financing conditions, and business operations before those developments become fully apparent in published financial statements. Insider transactions could therefore provide additional information about a company's prospects. If substantial insider selling consistently accompanies deteriorating profitability, investors and analysts might find these disclosures useful when evaluating financial risk. Conversely, if large sales occur during periods of improving profitability, transaction magnitude alone may provide a misleading signal.
Prior research establishes that insider trading can contain information relevant to investors, although the importance of particular transactions varies. Seyhun (1986) investigated insiders' trading profits and their implications for market efficiency, helping establish the informational significance of corporate insider activity. Lakonishok and Lee (2001) subsequently examined insider transactions across major U.S. exchanges and documented differences in the informativeness of purchases and sales. Their findings suggest that insider selling is not necessarily as informative as insider purchasing. These studies provide a foundation for examining whether disclosed transactions convey information beyond what investors already observe in market prices and financial reports.
Research examining accounting outcomes offers a more direct motivation for this study. Ke et al. (2003) found evidence that insiders trade in anticipation of economically meaningful future earnings disclosures. Piotroski and Roulstone (2005) further demonstrated that insider transactions can reflect both expectations about future cash flows and beliefs about stock misvaluation. These explanations are distinct. An insider may sell because a company's future earnings are expected to weaken, or because its shares appear overvalued despite relatively stable operating performance. Beneish and Vargus (2002) also connected abnormal insider trading with earnings quality and accrual persistence. Together, these findings suggest that insider transactions may contain accounting-relevant information, while leaving open the question of whether greater aggregate selling is associated with measurable deterioration in profitability.
Other evidence provides reasons to question a simple negative relationship. Cohen et al. (2012) demonstrated that predictable, routine insider transactions differ in informational content from less routine trading activity. This distinction matters when evaluating aggregate selling amounts. A company with substantial executive stock compensation or concentrated insider ownership may report large dollar sales without experiencing weaker financial performance. Similarly, firms of different sizes may generate very different transaction totals even when insiders have comparable financial motivations. These considerations suggest that a meaningful empirical examination should distinguish the amount sold from the information that a particular sale might convey.
Against this background, I investigate whether greater insider stock selling is associated with subsequent declines in company profitability. The study focuses on SEC-reporting publicly traded companies with recorded insider sales during 2015–2024. Financial performance is measured using return on assets (ROA), calculated as annual net income divided by total assets. This accounting-based measure examines profitability rather than stock-market returns. The analysis tests whether selling magnitude is related to financial deterioration in the next fiscal year, while retaining the earlier comparison of profitability before and during the selling fiscal year.
The principal research question is whether companies with larger insider-sale amounts experience greater declines in ROA after the fiscal year containing those sales. For a sale assigned to fiscal year 2020, the primary outcome is ROA in fiscal year 2021 minus ROA in fiscal year 2020. This timing separates the following-year accounting outcome from the fiscal year in which selling occurred. The primary independent variable is the total dollar value of insider stock sales, transformed using the natural logarithm of one plus sales. A secondary specification scales the sales amount by prior total assets. The hypothesis predicts a negative association between larger selling amounts and the subsequent change in profitability. These measures quantify selling magnitude; they do not establish whether selling is abnormal relative to an insider's own trading history.
To investigate the question, I combine SEC insider-transaction records with Compustat Fundamentals Annual. Company identifiers link the two sources, and actual transaction dates and company fiscal-period-end dates establish the selling fiscal year. The corrected selling-year dataset contains 26,967 company-fiscal-year observations from 5,400 companies. Linking those observations to eligible consecutive following fiscal years yields 25,147 observations from 4,976 companies for the primary future-performance analysis. The study examines firms with recorded selling; company-years without such transactions are not included. I estimate pooled ordinary least squares regressions and company and fiscal-year fixed-effects models, controlling for baseline profitability and size. Standard errors are clustered by company to account for dependence among repeated observations.
The future-performance findings do not support the expected negative relationship. The coefficient on log dollar sales is positive in the company fixed-effects model (0.002819, p < .001). However, when selling is scaled by prior company assets, the corresponding future-performance coefficient is not statistically significant (0.007035, p = .323). The pooled dollar-sales estimate is also positive (0.000740, p = .016), while the pooled asset-adjusted estimate is not statistically significant. The supplementary analysis comparing the selling fiscal year with its preceding year likewise produces positive associations, including a company fixed-effects coefficient of 0.008104 (p < .001) for log dollar sales. These results distinguish the following-year test from the contemporaneous accounting comparison and show that conclusions differ across selling measures.
This study contributes to accounting analytics by linking public transaction disclosures with company-level profitability across a multi-year sample and by explicitly examining the timing of financial outcomes. The findings are relevant to investors and financial analysts evaluating whether disclosed selling amounts offer a warning about weakening business performance. They do not show that insider selling causes improvements in profitability, nor do they establish out-of-sample predictive accuracy. The sample excludes nonselling company-years and does not identify unusually large sales relative to insiders' historical holdings or trading patterns. Unobserved company conditions and varying reasons for selling may also influence the estimates. Accordingly, the analysis provides evidence about conditional associations with following-year ROA rather than a definitive trading or forecasting rule.
II. BACKGROUND AND HYPOTHESIS DEVELOPMENT
Information asymmetry and insider transactions
Corporate insiders may learn about changes in operating conditions before outside shareholders receive the same information. Executives and directors can observe developments in demand, costs, financing, and business strategy as they occur, whereas investors generally rely on periodic financial statements and other public disclosures. This information asymmetry creates a reason to examine insider stock transactions. An executive who anticipates weakening operations might reduce personal exposure to the company's shares before the deterioration becomes evident in reported earnings. A disclosed sale, however, reveals a transaction rather than the information or motivation behind it.
Seyhun (1986) studied insider trading profits, the costs of trading, and market efficiency, establishing the relevance of insiders' transactions to information in securities markets. Lakonishok and Lee (2001) found that insiders' purchases were more informative about subsequent stock returns than their sales, which had little aggregate predictive ability in their setting. Their evidence is an important qualification for this project: the existence of an informational advantage does not imply that the dollar amount of selling is a reliable negative signal. Furthermore, findings about stock returns cannot automatically be transferred to accounting profitability. Share prices reflect expectations and valuation as well as reported operating results.
Connections to reported earnings and profitability
Studies of accounting outcomes provide a more direct reason to investigate insider sales and company performance. Ke et al. (2003) found evidence that insiders traded before economically significant earnings disclosures, including the eventual interruption of strings of consecutive quarterly earnings increases. Their analysis suggests that insiders can possess earnings-related information well before its public release. Piotroski and Roulstone (2005) reported that insider transactions reflected both information about future cash-flow realizations and contrarian beliefs about security valuation. These mechanisms imply different interpretations of selling: an insider might anticipate weaker business fundamentals, perceive the stock to be overpriced, or respond to both conditions.
Beneish and Vargus (2002) examined how abnormal insider trading relates to earnings quality and accrual pricing. Their findings link insider activity to the interpretation and persistence of accounting earnings, particularly where accruals warrant scrutiny. The relevance to this study is conceptual rather than an exact match of measures. Those authors analyze trading and specific earnings-quality properties; the present project examines total selling amounts and changes in annual return on assets (ROA). Neither an abnormal-trading measure nor an accrual-persistence model is estimated here.
ROA provides an accounting-based comparison that differs from studies of insider-trading profits or security returns. I calculate ROA as annual net income divided by total assets in the same fiscal period. The primary outcome is the change from ROA in the fiscal year containing insider sales to ROA in the following fiscal year. For example, a sale assigned to fiscal year 2020 is related to the change in ROA from 2020 to 2021. A negative difference indicates weaker net income relative to assets in the following fiscal year. This annual measure can reflect unusual gains or losses, changes in the asset base, and other accounting effects unrelated to insider transactions. It supports a test of subsequent accounting outcomes, not a direct measure of insiders' private knowledge.
Why large sales may not indicate financial deterioration
Corporate insiders sell for reasons beyond expectations of poor performance. Diversifying concentrated personal wealth, paying taxes, meeting liquidity needs, and executing scheduled transactions can all generate sales while company prospects remain favorable. Jagolinzer (2009) examined transactions under Rule 10b5-1 trading plans and found evidence of strategic timing among some participants. This result cautions against treating a planned trade as automatically uninformed; at the same time, the existence of trading plans and personal motives makes it inappropriate to label every reported sale as informed or opportunistic.
Cohen et al. (2012) distinguished routine insider trades from opportunistic transactions using patterns in insiders' historical behavior. Routine trading had little predictive value for future stock returns in their analysis, whereas opportunistic trades were more informative. The distinction depends on identifying transaction patterns, not simply ranking firms by total dollars sold. Our available measure does not classify an insider's trades as routine or opportunistic. Accordingly, an association between aggregate selling and ROA cannot be interpreted as evidence that insiders acted on private information.
Company size further complicates comparisons. Firms with more executives, larger equity-compensation programs, or higher share values may report larger sales even if individual insiders sell similar fractions of their holdings. This study addresses scale by controlling for prior total assets and estimating a separate specification in which total insider-sale dollars are divided by prior assets. The denominator makes sale amounts more comparable with respect to accounting size, but it is not the percentage of insider holdings sold. Nor does it establish whether selling is abnormal relative to a company's or an executive's historical activity. Those distinctions are essential when interpreting the predictor.
The sample includes only company-fiscal-years with recorded insider sales. It therefore compares selling intensity among selling observations rather than sellers with company-years without recorded sales. The primary future-performance sample additionally requires an eligible consecutive following fiscal year with available financial data. These restrictions can produce selection bias: firms excluded for missing future records or absent selling may differ systematically in ownership, compensation arrangements, financial condition, or reporting coverage. Consequently, conclusions about all publicly traded firms, or about the decision to sell rather than not sell, remain outside the study's scope.
Hypothesis development
The preceding evidence supports a directional expectation but does not guarantee its outcome. If insiders with unfavorable information reduce their stock exposure before weaker financial results become public, larger selling amounts may be associated with deterioration in subsequent accounting profitability. Studies connecting insider trades to forthcoming earnings and cash-flow information support that possibility (Ke et al., 2003; Piotroski & Roulstone, 2005). In contrast, routine trading, portfolio decisions, and company scale can obscure or reverse such a relationship when sales are aggregated across firms (Lakonishok & Lee, 2001; Cohen et al., 2012). The empirical question is whether the proposed negative association remains observable when profitability is measured in the fiscal year after the selling year.
The main independent variable is the natural logarithm of one plus total reported insider-sale value in dollars. An alternative specification uses the logarithm of one plus insider sales divided by prior total assets. The primary dependent variable is the change in net income-based ROA from the fiscal year containing reported sales to the following fiscal year. The primary regressions control for selling-year ROA, prior company size, and fiscal-year effects; the within-company specification also includes company fixed effects. A supplementary analysis retains the earlier comparison of selling-year ROA with the preceding year's ROA. These specifications address some observable differences and time-invariant firm characteristics but cannot remove all confounding influences.
H1: Greater insider stock selling is negatively associated with the change in company return on assets from the fiscal year containing insider sales to the following fiscal year.
H1 predicts a negative coefficient on the insider-selling measure. A statistically significant positive coefficient would contradict that directional prediction; a statistically insignificant coefficient would not support the expected negative relationship. The future-performance test uses a fiscal year after the period containing the transaction, whereas the supplementary preceding-to-selling-year comparison can include months before the trade. The future test therefore more closely addresses the original proposal's timing, but neither analysis by itself demonstrates out-of-sample predictive accuracy, proves that insiders held private adverse information, or establishes that insider selling causes changes in corporate profitability.


III. RESEARCH DESIGN
Data sources and sample construction
This study combines transaction-level insider-selling records from the U.S. Securities and Exchange Commission (SEC) with Compustat Fundamentals Annual accounting data (S&P Global Market Intelligence, n.d.). I obtained the SEC data from 40 quarterly Form 3, 4, and 5 datasets covering calendar years 2015–2024 (U.S. Securities and Exchange Commission, 2015–2024). The transaction records contain issuer identifiers, transaction dates, transaction codes, share quantities, and reported prices. The analysis focuses on recorded sales rather than treating missing transactions as zero selling. SEC transaction code S identifies an open-market or private sale; the code does not, by itself, establish why an insider sold (U.S. Securities and Exchange Commission [SEC], n.d.).
Issuer Central Index Key (CIK) identifiers were linked to Compustat GVKEYs through a company-link table. The identifier match produced 798,944 sale transactions associated with 6,239 companies. Each transaction was assigned to the first eligible company fiscal-period end occurring on or after its transaction date. Sale amounts were then aggregated within company-fiscal periods, and the immediately preceding annual Compustat observation supplied baseline financial information. This approach uses actual period-end dates because a calendar-year transaction need not fall within a company’s same-numbered fiscal year. After fiscal-period alignment, the dataset contained 29,923 company-fiscal-year observations.
I retained U.S.-dollar, standard-format, consolidated industrial financial records and applied documented screening rules. Required financial values and transaction amounts had to be valid; assets had to be positive; paired financial periods had to be consecutive and chronologically consistent. Observations with insider sales above $100 billion or absolute annual return on assets (ROA) above 100% were excluded under explicit extreme-value rules. These exclusions are screening thresholds, not winsorization. Because exclusion flags can overlap, the 2,956 removed observations were counted once each. The cleaned sample contains 26,967 company-fiscal-years from 5,400 companies. It includes only observations with reported insider sales and therefore cannot directly compare sellers with firms having no recorded sales. Unlike the proposed U.S.-domiciled nonfinancial sample, the final sample was not screened by country of incorporation or SIC industry. Of the 26,967 selling-year observations, 1,255 have non-U.S. Compustat incorporation codes and 6,126 have SIC codes in the 6000–6999 finance, insurance, and real-estate sector; these counts may overlap.
Variable measurement and temporal alignment
The primary outcome measures subsequent profitability: FUTURE_ROA_CHANGE = ROA in the fiscal year after insider selling (t + 1) minus ROA in the selling fiscal year (t). For each annual record, ROA equals Compustat net income (NI) divided by total assets (AT) from that same year, rather than operating income divided by average assets. Following years are matched using actual Compustat fiscal-end dates 300–430 days apart; missing or nonpositive future assets and absolute future ROA above 100% are excluded. This yields 25,147 company-fiscal-years from 4,976 companies. Regressions use ROA ratios; descriptive changes are reported in percentage points.
For comparison, the supplementary selling-year outcome from Steps 8–11 is ROA in year t minus ROA in the preceding fiscal year (t − 1). This earlier measure does not isolate results after the sale, because transactions can occur at any date within year t. The future outcome covers the following fiscal year, not a fixed 12-month period from each sale.
The main independent variable is ln(1 + TOTAL_INSIDER_SALES), where TOTAL_INSIDER_SALES sums the recorded shares disposed of multiplied by reported transaction prices, in U.S. dollars, within a company-fiscal year. The logarithm moderates the skewness of dollar sales. As an alternative scaling measure, I use ln(1 + TOTAL_INSIDER_SALES / PRE_TOTAL_ASSETS_USD), converting Compustat assets reported in millions of dollars into dollars. This ratio reflects selling relative to company accounting size; it is neither the proportion of insider holdings sold nor a measure of abnormal trading relative to an insider’s history.
Empirical specifications and inference
The primary pooled ordinary least squares (OLS) model relates future ROA change to log insider sales, ROA in the selling year, the natural logarithm of preceding-year total assets, and selling-fiscal-year indicators. Company fixed effects additionally use within-company variation among firms with two or more eligible observations. Both models also use asset-scaled selling. The supplementary models instead explain preceding-to-selling-year ROA change and control for preceding-year ROA, company size, and the same types of year and company effects. Fixed effects address stable company differences and common annual conditions, but these models estimate associations rather than causal effects.
Standard errors are clustered by company to accommodate heteroscedasticity and within-company error dependence (Petersen, 2009). The pooled future dollar-sales model includes a Breusch–Pagan heteroscedasticity check. The supplementary analysis also examined variance inflation factors, residual patterns, and a Wooldridge–Drukker-style panel serial-correlation test (Drukker, 2003). That serial-correlation test was applied to the supplementary panel, not separately to the new future-outcome model; its findings are reported in Section IV.
Descriptive analyses summarize ROA changes, sales quartiles, and correlations. The supplementary robustness test caps the top 1% of the transformed asset-scaled predictor; Step 12 uses uncapped measures. Selection of selling company-years with available future records, unobserved sale motives, and time-varying confounders limits interpretation. Neither model tests out-of-sample forecasting.
IV. SAMPLE SELECTION, DESCRIPTIVE STATISTICS, AND RESULTS
Sample Selection
SEC insider-sale records linked to Compustat produced 798,944 transactions from 6,239 companies. Fiscal-date matching assigned 792,864 transactions to annual periods, leaving 6,080 unmatched. Aggregation yielded 29,923 company-fiscal-year observations before screening. SEC sales occurred during 2015–2024, although Compustat fiscal-year labels may begin in 2014 (Table 1).
After removing 2,956 distinct observations for missing or invalid financial values, timing problems, or extreme sales/ROA, the supplementary selling-year sample contains 26,967 observations from 5,400 companies. Step 12 then excluded 1,487 records lacking a following fiscal year, 42 with nonannual intervals, eight with invalid financial data, and 283 with extreme following-year ROA. The primary future sample thus contains 25,147 observations from 4,976 firms; its fixed-effects subset comprises 24,315 observations from 4,144 firms. Neither sample includes nonselling company-years.
Descriptive Statistics and Selling Patterns
Table 2 reports strongly right-skewed insider selling: median annual sales are $3.23 million, compared with a mean of $77.35 million. In the 26,967-observation supplementary sample, median ROA rises from 1.896% in the preceding fiscal year to 1.918% in the selling fiscal year; the median company-year change is +0.0247 percentage points (pp). For the primary future sample, the median change from the selling fiscal year to its next consecutive fiscal year is −0.0184 pp (mean −0.3730 pp), and 50.53% of observations exhibit a decline. Because these outcomes use different periods and samples, their summary statistics are not interchangeable.
In the supplementary selling-year analysis, the lowest dollar-sales quartile has median ΔROA of −0.099 pp and a 53.56% decline frequency, compared with +0.404 pp and 42.92% in the highest quartile. By contrast, the future sample does not show a clear unadjusted decline pattern: the proportions with falling next-year ROA are 49.56% in the lowest dollar-sales quartile and 49.98% in the highest. Figure 1 describes selling-year and prior-year ROA patterns, not a future prediction.
Correlations and Primary Future-Profitability Results
Table 4 contains correlations from the supplementary 26,967-observation sample, where the Pearson correlation between log sales and preceding-to-selling-year ΔROA is +0.054 and the Spearman correlation for raw sales is +0.091. Prior ROA correlates with that change at −0.356, partly mechanically because prior ROA enters its calculation. In the independently reconstructed future sample, the unadjusted Pearson correlation between log sales and next-year ΔROA is −0.011, close to zero. Consequently, the regression coefficients should not be interpreted as strong standalone predictive signals.
Table 3 reports the primary following-year regressions. The log-dollar-sales coefficient is positive in pooled OLS (+0.000739, SE = 0.000308, p = .016) and in company and year fixed effects (+0.002819, SE = 0.000447, p < .001). For large sale values, doubling sales corresponds to approximately +0.195 pp in subsequent ROA change under the fixed-effects estimate; this is an association, not a causal effect. In contrast, asset-scaled selling is statistically insignificant in pooled OLS (−0.000053, p = .992) and firm fixed effects (+0.007035, p = .323). The primary fixed-effects model uses 24,315 observations from 4,144 companies and reports within R² of .4194 for log sales. The two transformations differ, so their coefficients are not directly comparable.
Table 5 preserves the supplementary preceding-to-selling-year regressions. The dollar-sales coefficient is positive in pooled OLS (+0.004314, SE = 0.000320, p < .001) and in company and year fixed effects (+0.008104, SE = 0.000455, p < .001). The latter uses 26,034 company-years from 4,467 firms. Its within-transformed R² is .4659, versus pooled R² of .1556; these fit measures refer to different transformations. These findings describe profitability changes during the selling year, rather than subsequent financial deterioration.
Prior ROA coefficients are negative in both supplementary models (−0.3058 pooled; −0.8483 fixed effects), partly because the previous-year value appears in the dependent-variable difference. The sign on log preceding-year assets changes between pooled and within-company specifications; this difference cautions against interpreting cross-firm comparisons as within-firm effects.
Supplementary Size-Adjusted Analysis and Model Diagnostics
Table 6 reports the supplementary asset-scaled selling analysis, where median insider sales equal 0.161% of previous-year assets. The coefficient is positive in pooled OLS (+0.044020, p < .001) and company fixed effects (+0.048078, p < .001); upper-tail capping also yields a positive coefficient (+0.111559, p < .001). These supplementary findings contrast with the statistically insignificant asset-scaled future-performance coefficients in Table 3. Figure 2 shows that selling-year ROA declines occur in 53.25% of the lowest asset-scaled quartile and 43.79% of the highest.
Diagnostics support using company-clustered standard errors. For the primary future dollar-sales pooled regression, the Breusch–Pagan statistic is 2,258.16 (p < .001). In supplementary models, the Breusch–Pagan statistic is 2,356.12 (p < .001), and variance inflation factors range from 1.13 to 1.29. A Wooldridge–Drukker-style first-difference residual test applied only to the supplementary panel rejects no first-order serial correlation, F(1, 3325) = 634.23, p < .001, from 14,388 three-year sequences across 3,326 firms (Drukker, 2003). Clustered errors address within-firm dependence but not confounding or sample selection.
Taken together, the primary future-year regressions do not support the hypothesized negative association between sale magnitude and subsequent ROA change. Dollar-sales associations are positive after adjustment, whereas asset-scaled associations are not statistically distinguishable from zero; unadjusted future patterns are weak. The earlier selling-year results provide context but cannot substitute for the following-year test. Neither analysis isolates unusually abnormal sales, includes nonselling company-years, establishes causation, or demonstrates out-of-sample forecast accuracy. Thus, observed sale totals alone provide limited evidence of an early warning of corporate financial deterioration.
V. CONCLUSION
Insider stock sales may signal concerns about company performance, but the amount sold cannot establish an insider’s motive. This study tested whether larger sales in a fiscal year were associated with declining return on assets (ROA) in the following year. SEC transactions from 2015–2024 were matched with Compustat accounting records. The corrected selling-year sample included 26,967 company-years from 5,400 companies; 25,147 company-years from 4,976 companies had eligible future financial data. ROA equals net income divided by total assets.
The primary future-year regressions did not support the hypothesized negative association. Log dollar sales were positively associated with subsequent ROA changes in the company and fiscal-year fixed-effects model (β = 0.002819, p < .001). However, the asset-scaled selling coefficient was not statistically significant (β = 0.007035, p = .323). Supplementary preceding-to-selling-year analyses also showed positive associations but concern a different outcome period.
These findings caution investors and analysts against treating large disclosed sales as stand-alone warnings of weaker fundamentals. The study contributes to accounting analytics by distinguishing transaction magnitude from subsequent accounting outcomes. It does not establish causation or measure abnormal sales relative to insiders’ holdings or trading histories. The sample excludes nonselling company-years and does not strictly follow the proposal’s U.S.-nonfinancial population; annual differences do not isolate performance occurring after each sale date. Future research should include nonsellers, insider-specific trading histories, and transaction-timed quarterly outcomes.
REFERENCES
Beneish, M. D., & Vargus, M. E. (2002). Insider trading, earnings quality, and accrual mispricing. The Accounting Review, 77(4), 755–791. https://doi.org/10.2308/accr.2002.77.4.755
Cohen, L., Malloy, C., & Pomorski, L. (2012). Decoding inside information. The Journal of Finance, 67(3), 1009–1043. https://doi.org/10.1111/j.1540-6261.2012.01740.x
Drukker, D. M. (2003). Testing for serial correlation in linear panel-data models. The Stata Journal, 3(2), 168–177. https://doi.org/10.1177/1536867X0300300206
Jagolinzer, A. D. (2009). SEC Rule 10b5-1 and insiders’ strategic trade. Management Science, 55(2), 224–239. https://doi.org/10.1287/mnsc.1080.0928
Ke, B., Huddart, S., & Petroni, K. (2003). What insiders know about future earnings and how they use it: Evidence from insider trades. Journal of Accounting and Economics, 35(3), 315–346. https://doi.org/10.1016/S0165-4101(03)00036-3
Lakonishok, J., & Lee, I. (2001). Are insider trades informative? The Review of Financial Studies, 14(1), 79–111. https://doi.org/10.1093/rfs/14.1.79
Petersen, M. A. (2009). Estimating standard errors in finance panel data sets: Comparing approaches. The Review of Financial Studies, 22(1), 435–480. https://doi.org/10.1093/rfs/hhn053
Piotroski, J. D., & Roulstone, D. T. (2005). Do insider trades reflect both contrarian beliefs and superior knowledge about future cash flow realizations? Journal of Accounting and Economics, 39(1), 55–81. https://doi.org/10.1016/j.jacceco.2004.01.003
S&P Global Market Intelligence. (n.d.). Compustat Fundamentals Annual [Data set]. https://www.spglobal.com/market-intelligence/en/solutions/products/fundamental-data
Seyhun, H. N. (1986). Insiders’ profits, costs of trading, and market efficiency. Journal of Financial Economics, 16(2), 189–212. https://doi.org/10.1016/0304-405X(86)90060-7
U.S. Securities and Exchange Commission. (2015–2024). Insider transactions data sets [Data set]. https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets
U.S. Securities and Exchange Commission. (n.d.). Form 4: Statement of changes in beneficial ownership of securities [Instructions]. https://www.sec.gov/files/form4.pdf
APPENDIX A – VARIABLE DESCRIPTIONS
	Variable
	Definition and measurement

	FUTURE_ROA_CHANGE
	Primary outcome: ROA in first consecutive following fiscal year (t + 1) minus ROA in the selling fiscal year (t).

	SELLING_YEAR_
ROA_CHANGE
	Supplementary outcome: ROA in selling fiscal year (t) minus ROA in preceding fiscal year (t − 1).

	ROA
	Net income (Compustat NI) divided by same-fiscal-year total assets (Compustat AT); ratio units in regressions.

	TOTAL_INSIDER_SALES
	Within-company selling-fiscal-year total of reported shares sold × reported transaction price, in U.S. dollars.

	LOG_SALES
	Natural logarithm of 1 + total insider sales, in dollars.

	LOG_SALES_TO_ASSETS
	Natural logarithm of 1 + total insider-sale dollars divided by preceding fiscal-year assets in dollars.

	CURRENT_ROA
	ROA in the selling fiscal year (t), included as a control in the primary future-year regression.

	PRE_ROA
	ROA in the preceding fiscal year (t − 1), included as a control in supplementary selling-year regressions.

	LOG_PRE_ASSETS
	Natural logarithm of total assets in the preceding fiscal year (t − 1); accounting values converted to consistent scale.

	Fiscal-year effects
	Indicators for the fiscal year to which insider transactions were correctly assigned, based on actual company fiscal-year-end dates.

	Company fixed effects
	Time-invariant issuer controls estimated from within-company variation in observations with eligible repeated fiscal periods.


Note. Sales scaled by company assets are not equivalent to sales relative to insiders’ holdings or abnormal selling relative to an insider’s trading history. The following-year outcome is an annual fiscal-period comparison, not an event-study window immediately after each sale.
Table 1
Sample selection and cleaning reconciliation
	Sample stage or exclusion criterion
	Count

	Matched sale transactions
	798,944

	Initially linked issuing companies
	6,239

	Transactions lacking an eligible fiscal-period end
	6,080

	Transactions assigned to fiscal periods
	792,864

	Company-fiscal-years before financial screens
	29,923

	Companies represented before financial screens
	6,225

	Missing financial values (flag)
	1,183

	Invalid sale values (flag)
	674

	Absolute annual ROA > 100% (flag)
	1,214

	Insider sales > $100 billion (flag)
	20

	Invalid assets (flag)
	13

	Inconsistent timing (flag)
	202

	Distinct company-fiscal-years excluded
	2,956

	Final company-fiscal-years
	26,967

	Final companies
	5,400

	No following Compustat fiscal period
	1,487

	Next fiscal interval not annual
	42

	Invalid following-year income or assets
	8

	Following-year |ROA| > 100%
	283

	Distinct observations excluded in future screen
	1,820

	Primary future-performance company-years
	25,147

	Companies in primary future sample
	4,976


Note. Initial cleaning flags can overlap; 2,956 is the number of distinct excluded company-years. Future-year exclusions are counted sequentially and sum to 1,820. The 2015–2024 SEC transaction dates do not imply identical fiscal-year labels.
Table 2
Descriptive statistics for the final sample
	Variable
	Mean
	Median
	SD
	25th pct.
	75th pct.

	Insider sales ($m)
	77.35
	3.23
	712.11
	0.49
	17.81

	Prior assets ($m)
	15,979.28
	1,762.09
	104,704.74
	439.71
	6,738.59

	Prior ROA (%)
	−1.958
	1.896
	18.153
	−2.577
	6.351

	Sale-year ROA (%)
	−1.957
	1.918
	18.358
	−2.517
	6.383

	Change in ROA (pp)
	0.0014
	0.0247
	13.4657
	−2.491
	2.453

	Sales/prior assets (%)
	5.979
	0.161
	71.533
	0.026
	1.109

	Future ROA change (pp)
	−0.3730
	−0.0184
	12.6695
	−2.6326
	2.1855


Note. Selling-year descriptive measures use N = 26,967; the final row for future ROA change uses N = 25,147. $m = millions of dollars; SD = standard deviation; pp = percentage points. ROA equals annual net income divided by same-period assets.
Table 3
Primary regressions: Future ROA change from selling year to following year
	Variable or statistic
	Pooled OLS
	Company + year FE

	Panel A: Log dollar sales
	
	

	Coefficient
	+0.000739**
	+0.002819***

	Firm-clustered SE
	(0.000308)
	(0.000447)

	95% confidence interval
	[0.000135, 0.001344]
	[0.001944, 0.003695]

	R²
	0.1327
	0.4194

	Panel B: Log sales/assets
	
	

	Coefficient
	−0.000053
	+0.007035

	Firm-clustered SE
	(0.005309)
	(0.007114)

	95% confidence interval
	[−0.010458, 0.010352]
	[−0.006908, 0.020979]

	R²
	0.1325
	0.4178

	Observations
	25,147
	24,315

	Companies
	4,976
	4,144

	Selling fiscal-year FE
	Yes
	Yes

	Company FE
	No
	Yes


Note. Dependent variable = following-year ROA minus selling-year ROA, in ratio units. Both models control for selling-year ROA and log prior assets. SEs are clustered by company; fixed-effects R² is within-transformed. ***p < .01; **p < .05; *p < .10.
Table 4
Pearson correlations among the main analysis variables
	Variable
	1
	2
	3
	4
	5

	1. ΔROA
	1.000
	
	
	
	

	2. Log dollar sales
	0.054
	1.000
	
	
	

	3. Prior ROA
	−0.356
	0.175
	1.000
	
	

	4. Log prior assets
	−0.028
	0.330
	0.390
	1.000
	

	5. Log sales/assets
	0.057
	0.351
	−0.075
	−0.185
	1.000


Note. Table 4 uses N = 26,967 and examines preceding-to-selling-year ROA change only; it is not the correlation matrix for the following-year outcome. Ratios are calculated using dollar-consistent assets.
Table 5
Supplementary association with preceding-to-selling-year ROA change
	Variable or statistic
	Pooled OLS
	Company + year FE

	ln(1 + insider dollar sales)
	0.004314***
	0.008104***

	Firm-clustered SE
	(0.000320)
	(0.000455)

	Prior ROA
	−0.305815***
	−0.848346***

	Log prior assets
	0.007166***
	−0.028153***

	Fiscal-year fixed effects
	Yes
	Yes

	Company fixed effects
	No
	Yes

	Observations
	26,967
	26,034

	Companies
	5,400
	4,467

	Reported R²
	0.1556
	0.4659


Note. Dependent variable = selling-year ROA minus preceding-year ROA, in ratio units. Standard errors (SEs) are clustered by company. Fixed-effects R² is from the within-transformed model. ***p < .01; **p < .05; *p < .10.
Table 6
Supplementary asset-scaled selling and upper-tail sensitivity
	Model and predictor
	Coefficient
	Clustered SE
	N

	Pooled: ln(1 + sales/assets)
	0.044020***
	0.009514
	26,967

	Company FE: ln(1 + sales/assets)
	0.048078***
	0.008947
	26,034

	Company FE: ratio predictor capped at 99th percentile
	0.111559***
	0.012725
	26,034


Note. Supplementary dependent variable = selling-year ROA minus prior-year ROA. The third model caps only the transformed predictor at its 99th percentile; its coefficient cannot be compared directly with uncapped estimates. ***p < .01.
Figure 1
Median return on assets by fiscal-year label

Note. The curves depict the previous and selling fiscal years in the supplementary sample; selling-year ROA includes income earned before some transactions.
Figure 2
Proportion of company-fiscal-years with ROA declines by size-adjusted selling quartile

Note. Figure 2 presents the selling-year outcome for the supplementary sample; these percentages are not following-year deterioration rates.