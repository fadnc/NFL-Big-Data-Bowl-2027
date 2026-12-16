# Classical model feasibility for Dagger exit speed retention

The feasibility question is whether the selected Dagger exit metric improves predictions of first-season mean supplied separation over standard Combine sprint timing. Models share the same 31 development WRs with an assigned two-phase attempt and at least 20 outcome observations. Error values are in source separation units.

The 40-yard and 10-yard timing fields have 2 and 2 missing values among these players, respectively.

Each draft class is predicted using the other class, yielding one out-of-fold prediction per player per model. The 2023 test fold trains on 2024, so this is cross-cohort feasibility. Preprocessing is fitted inside each training fold. Ridge uses alpha 1. The tree has maximum depth two and a minimum leaf size of five. Both were fixed before fitting. The 2025 directional check was previously opened and its outcomes are outside this exercise.

| Test draft class | Model | Players | MAE | RMSE |
| --- | --- | --- | --- | --- |
| 2023 | Training mean | 16 | 0.416 | 0.717 |
| 2023 | Ridge timing | 16 | 0.490 | 0.782 |
| 2023 | Ridge retention | 16 | 0.356 | 0.658 |
| 2023 | Ridge timing + retention | 16 | 0.401 | 0.714 |
| 2023 | Shallow tree timing | 16 | 0.396 | 0.684 |
| 2023 | Shallow tree timing + retention | 16 | 0.351 | 0.661 |
| 2024 | Training mean | 15 | 0.398 | 0.475 |
| 2024 | Ridge timing | 15 | 0.425 | 0.537 |
| 2024 | Ridge retention | 15 | 0.331 | 0.377 |
| 2024 | Ridge timing + retention | 15 | 0.391 | 0.493 |
| 2024 | Shallow tree timing | 15 | 0.668 | 0.746 |
| 2024 | Shallow tree timing + retention | 15 | 0.668 | 0.746 |
| Pooled | Training mean | 31 | 0.408 | 0.612 |
| Pooled | Ridge timing | 31 | 0.459 | 0.675 |
| Pooled | Ridge retention | 31 | 0.344 | 0.540 |
| Pooled | Ridge timing + retention | 31 | 0.396 | 0.617 |
| Pooled | Shallow tree timing | 31 | 0.527 | 0.714 |
| Pooled | Shallow tree timing + retention | 31 | 0.505 | 0.703 |

MAE change is computed on matched players. Negative changes favor including retention.

| Test draft class | Model family | Paired players | MAE change with retention | Players with lower error | Ties |
| --- | --- | --- | --- | --- | --- |
| 2023 | Ridge | 16 | -0.089 | 13 | 0 |
| 2023 | Shallow tree | 16 | -0.044 | 11 | 0 |
| 2024 | Ridge | 15 | -0.034 | 9 | 0 |
| 2024 | Shallow tree | 15 | 0.000 | 0 | 11 |
| Pooled | Ridge | 31 | -0.062 | 22 | 0 |
| Pooled | Shallow tree | 31 | -0.023 | 11 | 11 |

The feature was selected using these same two cohorts. Fold-wise model fitting avoids direct outcome leakage, while the pooled errors remain exploratory and can reflect earlier feature selection. Two small folds give limited evidence about future draft years.
