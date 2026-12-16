# Dagger development stress tests

Removing one player at a time produced Spearman rho from 0.371 to 0.488. All analyses use only the development classes. The selection and comparison use the same cohorts.

| Adjustment | Players | Rank association |
| --- | --- | --- |
| Unadjusted | 31 | 0.421 |
| Draft class | 31 | 0.397 |
| Draft class and eligible route count | 31 | 0.387 |
| Unadjusted, timing complete cases | 29 | 0.429 |
| Draft class, eligible route count and sprint splits | 29 | 0.302 |

Partial rank correlations are Pearson correlations between residuals of the ranked feature and outcome after projecting both on a draft-class indicator and the listed ranked controls. The timing comparison uses complete cases and reports its unadjusted association on the same players. Observed route count is an NFL opportunity measure assessed here as a sensitivity control. It can reflect selection or mediation and was never a predictive input.

| Usable retention | Players with ≥20 plays | Median observations | Median player mean separation |
| --- | --- | --- | --- |
| False | 19 | 174 | 3.119 |
| True | 31 | 199 | 3.080 |
