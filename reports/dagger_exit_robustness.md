# Dagger exit speed retention robustness

The 15-degree detector and Phase 05 opportunity floor define the development cohort. Each player contributes their median attempt-level retention. Common-player window comparisons use players with usable data under every window.

| Window | Draft cohort | Separation | Players | Spearman rho | 95% lower | 95% upper |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline | Both | Mean | 31 | 0.421 | 0.066 | 0.681 |
| Baseline | Both | Median | 31 | 0.392 | 0.004 | 0.653 |
| Baseline | 2023 | Mean | 16 | 0.344 | -0.195 | 0.756 |
| Baseline | 2024 | Mean | 15 | 0.425 | -0.067 | 0.743 |
| Baseline (common players) | Both | Mean | 31 | 0.421 | 0.066 | 0.681 |
| Earlier by 0.2 s (common players) | Both | Mean | 31 | 0.281 | -0.128 | 0.613 |
| Later by 0.2 s (common players) | Both | Mean | 31 | 0.398 | 0.043 | 0.692 |
| Radius 0.4 s (common players) | Both | Mean | 31 | 0.499 | 0.171 | 0.730 |
| Radius 0.6 s (common players) | Both | Mean | 31 | 0.483 | 0.153 | 0.720 |

Intervals are 95% percentile intervals from 5,000 bootstrap draws that resample players. The original association was selected from six comparisons on these development players. The intervals describe sampling variation in the selected cohort. The comparison does not adjust for route mix or opportunity.

## Independent review

The review packet (local file `figures/dagger_second_review_packet.pdf`) contains 25 shuffled trajectories with an unclear exit or a visual-to-detector discrepancy greater than four frames. It shows raw positions and frame numbers. The case key is stored separately. Independent annotations are pending.

## Frozen specification for a later 2025 directional check

Require both phases under the 15-degree detector with seven-sample cubic smoothing. Use the inclusive ±0.5 s exit window. Divide median speed over the last three samples by median speed over the first three. Treat entry speed below half the segment's interior 90th-percentile speed as missing. Take a player median across attempts. Use mean supplied separation in eligible draft-year plays with a minimum of 20 observations, as defined in Phase 05. Report player-level Spearman rho and the 95% bootstrap interval. Treat the estimate as directional.
