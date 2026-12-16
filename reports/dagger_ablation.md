# Dagger feature ablation

Negative change favors the candidate. Comparisons pair the same players on the fixed development predictions. The forward check tests 2024 after training on 2023. The 40-observation check subsets the existing predictions, with the original model fits.

Intervals resample paired player errors 5,000 times, conditional on the fitted models. They omit training variability and do not correct the earlier selection of exit retention.

| Reference | Candidate | Evaluation subset | Players | Change in MAE | 95% lower | 95% upper |
| --- | --- | --- | --- | --- | --- | --- |
| Ridge timing | Ridge timing + retention | Both classes | 31 | -0.062 | -0.101 | -0.024 |
| Ridge timing | Ridge timing + retention | Forward 2024 | 15 | -0.034 | -0.085 | 0.015 |
| Ridge timing | Ridge timing + retention | At least 40 observations | 29 | -0.061 | -0.102 | -0.020 |
| Training mean | Ridge retention | Both classes | 31 | -0.064 | -0.130 | -0.001 |
| Training mean | Ridge retention | Forward 2024 | 15 | -0.067 | -0.183 | 0.038 |
| Training mean | Ridge retention | At least 40 observations | 29 | -0.053 | -0.122 | 0.012 |
| Training mean | Ridge timing + retention | Both classes | 31 | -0.011 | -0.095 | 0.075 |
| Training mean | Ridge timing + retention | Forward 2024 | 15 | -0.007 | -0.165 | 0.159 |
| Training mean | Ridge timing + retention | At least 40 observations | 29 | -0.007 | -0.095 | 0.084 |
| Shallow tree timing | Shallow tree timing + retention | Both classes | 31 | -0.023 | -0.082 | 0.039 |
| Shallow tree timing | Shallow tree timing + retention | Forward 2024 | 15 | 0.000 | 0.000 | 0.000 |
| Shallow tree timing | Shallow tree timing + retention | At least 40 observations | 29 | -0.015 | -0.073 | 0.047 |
