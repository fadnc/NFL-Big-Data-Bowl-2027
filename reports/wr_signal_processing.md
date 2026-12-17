# WR tracking signal processing

The two drills were selected from the strict Day 2 WR cohort. Only Combine PLAYER rows were used. Attempts retain source order and the full Day 2 attempt key. No NFL outcomes informed this comparison.

| Drill | Unique players | Attempts | Frames |
| --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | 83 | 88 | 5816 |
| SLANT_ROUTE_LEFT | 83 | 86 | 3466 |

| Drill | Min span (s) | Median span (s) | Max span (s) | Nonpositive steps | Other positive steps | Missing time | Missing XY | Segments | Compared |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | 4.800 | 6.300 | 14.200 | 0 | 0 | 0 | 0 | 88 | 88 |
| SLANT_ROUTE_LEFT | 2.000 | 4.200 | 5.400 | 0 | 0 | 0 | 0 | 86 | 86 |

## Smoothing sensitivity

Compared second-order finite differences with cubic Savitzky–Golay (SG) position smoothing and analytical first derivatives at 5, 7 and 9 samples. Measures are medians of within-player segment medians by drill. All comparisons use identical interior samples at least four frames from each end.

| Drill | Method | Median absolute speed difference vs s | Speed roughness | Peak speed ratio vs raw | Turn time shift (s) | Max XY shift |
| --- | --- | --- | --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | Finite difference | 0.053 | 0.120 | 1.000 | 0.000 | 0.000 |
| DAGGER_ROUTE_LEFT | SG 5 | 0.067 | 0.167 | 1.003 | 0.000 | 0.018 |
| DAGGER_ROUTE_LEFT | SG 7 | 0.044 | 0.063 | 1.001 | 0.050 | 0.021 |
| DAGGER_ROUTE_LEFT | SG 9 | 0.037 | 0.038 | 0.999 | 0.000 | 0.022 |
| SLANT_ROUTE_LEFT | Finite difference | 0.051 | 0.106 | 1.000 | 0.000 | 0.000 |
| SLANT_ROUTE_LEFT | SG 5 | 0.064 | 0.148 | 1.001 | 0.000 | 0.017 |
| SLANT_ROUTE_LEFT | SG 7 | 0.042 | 0.057 | 1.000 | 0.100 | 0.019 |
| SLANT_ROUTE_LEFT | SG 9 | 0.033 | 0.033 | 1.000 | 0.100 | 0.021 |

Roughness is the median absolute second difference of estimated speed. The turn diagnostic finds the strongest absolute heading difference over a 0.4 s window, masking low-speed endpoints from the finite-difference trace. It can select a different turn when an attempt has several bends. Neither the raw peak nor this timestamp is ground truth. Numerical comparison with supplied s does not verify that its scale, filtering, or physical units match the position-derived values. Keep x and y in source units and derivatives in source units per second. No axis flip or cross-attempt alignment was applied. Drill labels do not establish coordinate conventions.

| Drill | Method | 90th percentile turn shift (s) | 90th percentile absolute peak ratio change |
| --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | Finite difference | 0.000 | 0.000 |
| DAGGER_ROUTE_LEFT | SG 5 | 0.100 | 0.007 |
| DAGGER_ROUTE_LEFT | SG 7 | 0.100 | 0.008 |
| DAGGER_ROUTE_LEFT | SG 9 | 0.100 | 0.010 |
| SLANT_ROUTE_LEFT | Finite difference | 0.000 | 0.000 |
| SLANT_ROUTE_LEFT | SG 5 | 0.000 | 0.005 |
| SLANT_ROUTE_LEFT | SG 7 | 0.100 | 0.008 |
| SLANT_ROUTE_LEFT | SG 9 | 0.180 | 0.009 |

Tail summaries use the 90th percentile across player medians within each drill.

## Provisional preprocessing rule

Use cubic SG with seven samples as the pilot default, with nine samples and finite differences as sensitivity checks. Seven samples was the shortest tested smoother to lower both speed roughness and numerical disagreement with supplied s relative to finite differences in both drills. Nine samples reduced both further. This pilot favors the shorter window to limit temporal support around short events. Break segments at missing timestamps or XY, nonpositive time steps, and every interval other than 100 ms. Do not interpolate across boundaries. Require at least 13 samples for comparisons so the common interior has at least five samples. Preserve raw frames and keep the first and last four samples out of derivative comparisons. Revisit this pilot setting before applying it to other drills or computing candidate metrics.

Trajectory and speed comparisons (local file `figures/wr_signal_processing.png`) show deterministic median-length examples. DAGGER_ROUTE_LEFT: median-length example (64 samples). SLANT_ROUTE_LEFT: median-length example (43 samples).
