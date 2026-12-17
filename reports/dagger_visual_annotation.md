# Dagger visual annotation and detector comparison

A single assistant visual review marked approximate bend centers on all 88 raw XY traces. The sheets showed sample numbers every four frames and no detector anchors. The reviewer knew the route studies and had seen a few earlier examples. Unclear exits were left blank. These annotations have no second-rater check or video reference.

A timing match falls within four frames (0.4 s) of the corresponding visual mark. A possible wrong-bend detection falls outside that window but within four frames of the other marked phase. Timing errors summarize detections with their own visual mark available. Rule selection maximizes attempts with both anchors matching, using the fraction of assigned pairs matching as a tiebreaker.

| Angle | Phase | Visual marks | Detected | Timing pairs | Within 0.4 s | Near other bend | Median absolute error (s) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 15 | entry | 88 | 51 | 51 | 38 | 0 | 0.300 |
| 15 | exit | 77 | 52 | 52 | 51 | 0 | 0.200 |
| 20 | entry | 88 | 25 | 25 | 20 | 0 | 0.300 |
| 20 | exit | 77 | 25 | 25 | 24 | 0 | 0.200 |

| Angle | Both anchors within 0.4 s | Share of assigned pairs |
| --- | --- | --- |
| 15 | 36 | 0.720 |
| 20 | 19 | 0.760 |

The **15°** rule was selected for descriptive comparison. The comparison uses the same annotated cohort used for rule selection.

Trajectory examples (local file `figures/dagger_visual_annotation.png`) show the visual marks and detector centers after scoring.

## Descriptive NFL comparison

The selected detector supplies one metric row per assigned phase per attempt. Aggregate attempts by player median and apply the existing first-season outcome and 20-observation floor. The 2025 cohort is counted here. Spearman correlations use 2023–2024 only, and do not adjust for opportunity or route mix.

| Split | Eligible players |
| --- | --- |
| development | 31 |
| held_out_2025 | 11 |

| Phase | Metric | Paired development players | Spearman rho |
| --- | --- | --- | --- |
| entry | M02_peak_deceleration | 31 | -0.007 |
| entry | M03_speed_retention | 31 | -0.230 |
| entry | M07_directional_efficiency | 31 | -0.065 |
| exit | M02_peak_deceleration | 31 | -0.243 |
| exit | M03_speed_retention | 31 | 0.421 |
| exit | M07_directional_efficiency | 31 | -0.228 |

These estimates describe this selected sample. The metrics remain unvalidated.
