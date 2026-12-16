# WR cut-window pilot

All metrics remain unvalidated. This report uses only Combine trajectories from the strict WR cohort. NFL outcomes played no role in detection, metric definition or sensitivity comparisons.

| Drill | Attempts | Detected | Players with a detected window | Detected with smaller search margin |
| --- | --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | 88 | 84 | 80 | 85 |
| SLANT_ROUTE_LEFT | 86 | 19 | 19 | 19 |

The last column repeats the detection with a six-frame instead of eleven-frame search margin on the same segments of at least 23 samples. It tests search-boundary sensitivity only. Those additional windows were not used for metrics.

## Detection and windows

Use contiguous 100 ms segments and seven-sample cubic Savitzky–Golay derivatives. Find the largest absolute direction change between velocity samples 0.2 s before and after each eligible anchor. Both endpoint speeds must reach half of the segment's interior 90th-percentile speed and the angle must reach 20 degrees. Ties use the earliest eligible anchor. A center must allow ±0.7 s of window support plus a four-frame edge guard. Keep at most one anchor per attempt. The angle threshold, speed rule and time scales are pilot choices. No cut labels were supplied, and the strongest turn may be a secondary bend or run-out turn.

The baseline window is ±0.5 s, inclusive. Compare ±0.4 s and ±0.7 s, the same baseline window shifted by ±0.2 s, and finite differences or nine-sample smoothing at the fixed baseline center. In a separate check, redetect with the alternate smoothing, the same speed floor and the same search bounds.

| Drill | Smoothing alternative | Redetected | Baseline windows | Median absolute shift (s) | Max absolute shift (s) |
| --- | --- | --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | finite_difference | 83 | 84 | 0.100 | 2.000 |
| DAGGER_ROUTE_LEFT | sg9 | 83 | 84 | 0.000 | 2.100 |
| SLANT_ROUTE_LEFT | finite_difference | 18 | 19 | 0.100 | 0.100 |
| SLANT_ROUTE_LEFT | sg9 | 17 | 19 | 0.000 | 0.100 |

## Metric definitions

Let U denote an unverified source coordinate unit. Acceleration and jerk are derived from position-based velocity. No supplied acceleration field, body orientation or physical distance conversion enters these estimates.

- **M01/M02** use the largest positive and negative tangential speed derivative magnitudes (U/s²).
- **M03** is exit speed divided by entry speed, using the last and first three samples. A low entry speed makes the ratio unavailable.
- **M04** is time from the lowest speed at or after the center to the first later sample reaching 95% of entry speed. Separate no detectable speed loss, low entry speed and windows that end before recovery. Only observed recoveries receive a time.
- **M05** is median speed divided samplewise by (1 + curvature × entry speed × 0.1 s), over samples above the speed floor (U/s). The scale is a pilot convention.
- **M06** integrates squared planar jerk by the trapezoidal rule (U²/s⁵). Longer windows can raise the integral by construction.
- **M07** divides net displacement by sampled path length. A zero path length makes it unavailable.
- **M09** is the peak magnitude of planar normal acceleration above the speed floor (U/s²).
- **M08, M10–M13** remain deferred. M08 and M11 need fixed composite definitions, M10 needs an independent intended heading, M12 needs airborne evidence, and M13 needs comparable paired directions.

## Sensitivity

Differences compare the same attempt under baseline and alternative settings, then take medians within player and across players. Rank correlation is descriptive and uses paired player medians. For recovery time, complete pairs require both settings to observe recovery, so the recovery status counts are reported separately.

| Drill | Alternative | Metric | Paired players | Median absolute difference | Spearman rho |
| --- | --- | --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | narrow | M01_peak_acceleration | 80 | 0.001 | 0.923 |
| DAGGER_ROUTE_LEFT | narrow | M02_peak_deceleration | 80 | 0.000 | 0.956 |
| DAGGER_ROUTE_LEFT | narrow | M03_speed_retention | 80 | 0.011 | 0.971 |
| DAGGER_ROUTE_LEFT | narrow | M04_reacceleration_s | 23 | 0.100 | 0.874 |
| DAGGER_ROUTE_LEFT | narrow | M05_curvature_adjusted_speed | 80 | 0.044 | 0.994 |
| DAGGER_ROUTE_LEFT | narrow | M06_squared_jerk_integral | 80 | 13.746 | 0.968 |
| DAGGER_ROUTE_LEFT | narrow | M07_directional_efficiency | 80 | 0.012 | 0.992 |
| DAGGER_ROUTE_LEFT | narrow | M09_peak_centripetal_acceleration | 80 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | narrow | M01_peak_acceleration | 19 | 0.169 | 0.798 |
| SLANT_ROUTE_LEFT | narrow | M02_peak_deceleration | 19 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | narrow | M03_speed_retention | 12 | 0.124 | 0.944 |
| SLANT_ROUTE_LEFT | narrow | M04_reacceleration_s | 0 | — | — |
| SLANT_ROUTE_LEFT | narrow | M05_curvature_adjusted_speed | 12 | 0.019 | 1.000 |
| SLANT_ROUTE_LEFT | narrow | M06_squared_jerk_integral | 19 | 9.814 | 0.849 |
| SLANT_ROUTE_LEFT | narrow | M07_directional_efficiency | 19 | 0.009 | 0.972 |
| SLANT_ROUTE_LEFT | narrow | M09_peak_centripetal_acceleration | 19 | 0.000 | 1.000 |
| DAGGER_ROUTE_LEFT | wide | M01_peak_acceleration | 80 | 0.000 | 0.966 |
| DAGGER_ROUTE_LEFT | wide | M02_peak_deceleration | 80 | 0.000 | 0.966 |
| DAGGER_ROUTE_LEFT | wide | M03_speed_retention | 80 | 0.020 | 0.936 |
| DAGGER_ROUTE_LEFT | wide | M04_reacceleration_s | 22 | 0.200 | 0.674 |
| DAGGER_ROUTE_LEFT | wide | M05_curvature_adjusted_speed | 80 | 0.207 | 0.981 |
| DAGGER_ROUTE_LEFT | wide | M06_squared_jerk_integral | 80 | 34.489 | 0.932 |
| DAGGER_ROUTE_LEFT | wide | M07_directional_efficiency | 80 | 0.026 | 0.978 |
| DAGGER_ROUTE_LEFT | wide | M09_peak_centripetal_acceleration | 80 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | wide | M01_peak_acceleration | 19 | 0.558 | 0.682 |
| SLANT_ROUTE_LEFT | wide | M02_peak_deceleration | 19 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | wide | M03_speed_retention | 7 | 0.301 | 1.000 |
| SLANT_ROUTE_LEFT | wide | M04_reacceleration_s | 0 | — | — |
| SLANT_ROUTE_LEFT | wide | M05_curvature_adjusted_speed | 7 | 0.043 | 0.964 |
| SLANT_ROUTE_LEFT | wide | M06_squared_jerk_integral | 19 | 34.867 | 0.909 |
| SLANT_ROUTE_LEFT | wide | M07_directional_efficiency | 19 | 0.019 | 0.967 |
| SLANT_ROUTE_LEFT | wide | M09_peak_centripetal_acceleration | 19 | 0.000 | 1.000 |
| DAGGER_ROUTE_LEFT | earlier | M01_peak_acceleration | 80 | 0.310 | 0.852 |
| DAGGER_ROUTE_LEFT | earlier | M02_peak_deceleration | 80 | 0.000 | 0.966 |
| DAGGER_ROUTE_LEFT | earlier | M03_speed_retention | 80 | 0.074 | 0.767 |
| DAGGER_ROUTE_LEFT | earlier | M04_reacceleration_s | 1 | 0.200 | — |
| DAGGER_ROUTE_LEFT | earlier | M05_curvature_adjusted_speed | 80 | 0.037 | 0.961 |
| DAGGER_ROUTE_LEFT | earlier | M06_squared_jerk_integral | 80 | 8.956 | 0.869 |
| DAGGER_ROUTE_LEFT | earlier | M07_directional_efficiency | 80 | 0.005 | 0.853 |
| DAGGER_ROUTE_LEFT | earlier | M09_peak_centripetal_acceleration | 80 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | earlier | M01_peak_acceleration | 19 | 0.541 | 0.677 |
| SLANT_ROUTE_LEFT | earlier | M02_peak_deceleration | 19 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | earlier | M03_speed_retention | 7 | 0.055 | 0.964 |
| SLANT_ROUTE_LEFT | earlier | M04_reacceleration_s | 0 | — | — |
| SLANT_ROUTE_LEFT | earlier | M05_curvature_adjusted_speed | 7 | 0.254 | 0.964 |
| SLANT_ROUTE_LEFT | earlier | M06_squared_jerk_integral | 19 | 10.602 | 0.911 |
| SLANT_ROUTE_LEFT | earlier | M07_directional_efficiency | 19 | 0.003 | 0.582 |
| SLANT_ROUTE_LEFT | earlier | M09_peak_centripetal_acceleration | 19 | 0.000 | 1.000 |
| DAGGER_ROUTE_LEFT | later | M01_peak_acceleration | 80 | 0.000 | 0.966 |
| DAGGER_ROUTE_LEFT | later | M02_peak_deceleration | 80 | 0.199 | 0.766 |
| DAGGER_ROUTE_LEFT | later | M03_speed_retention | 80 | 0.090 | 0.725 |
| DAGGER_ROUTE_LEFT | later | M04_reacceleration_s | 1 | 0.300 | — |
| DAGGER_ROUTE_LEFT | later | M05_curvature_adjusted_speed | 80 | 0.030 | 0.994 |
| DAGGER_ROUTE_LEFT | later | M06_squared_jerk_integral | 80 | 8.508 | 0.862 |
| DAGGER_ROUTE_LEFT | later | M07_directional_efficiency | 80 | 0.004 | 0.855 |
| DAGGER_ROUTE_LEFT | later | M09_peak_centripetal_acceleration | 80 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | later | M01_peak_acceleration | 19 | 0.349 | 0.444 |
| SLANT_ROUTE_LEFT | later | M02_peak_deceleration | 19 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | later | M03_speed_retention | 12 | 0.033 | 0.748 |
| SLANT_ROUTE_LEFT | later | M04_reacceleration_s | 0 | — | — |
| SLANT_ROUTE_LEFT | later | M05_curvature_adjusted_speed | 12 | 0.431 | 0.951 |
| SLANT_ROUTE_LEFT | later | M06_squared_jerk_integral | 19 | 10.037 | 0.895 |
| SLANT_ROUTE_LEFT | later | M07_directional_efficiency | 19 | 0.005 | 0.796 |
| SLANT_ROUTE_LEFT | later | M09_peak_centripetal_acceleration | 19 | 0.000 | 1.000 |
| DAGGER_ROUTE_LEFT | finite_difference | M01_peak_acceleration | 80 | 0.108 | 0.948 |
| DAGGER_ROUTE_LEFT | finite_difference | M02_peak_deceleration | 80 | 0.143 | 0.955 |
| DAGGER_ROUTE_LEFT | finite_difference | M03_speed_retention | 80 | 0.003 | 0.991 |
| DAGGER_ROUTE_LEFT | finite_difference | M04_reacceleration_s | 31 | 0.000 | 0.868 |
| DAGGER_ROUTE_LEFT | finite_difference | M05_curvature_adjusted_speed | 80 | 0.021 | 0.996 |
| DAGGER_ROUTE_LEFT | finite_difference | M06_squared_jerk_integral | 80 | 24.633 | 0.896 |
| DAGGER_ROUTE_LEFT | finite_difference | M07_directional_efficiency | 80 | 0.000 | 0.993 |
| DAGGER_ROUTE_LEFT | finite_difference | M09_peak_centripetal_acceleration | 80 | 0.120 | 0.944 |
| SLANT_ROUTE_LEFT | finite_difference | M01_peak_acceleration | 19 | 0.216 | 0.814 |
| SLANT_ROUTE_LEFT | finite_difference | M02_peak_deceleration | 19 | 0.000 | 0.726 |
| SLANT_ROUTE_LEFT | finite_difference | M03_speed_retention | 12 | 0.006 | 0.972 |
| SLANT_ROUTE_LEFT | finite_difference | M04_reacceleration_s | 0 | — | — |
| SLANT_ROUTE_LEFT | finite_difference | M05_curvature_adjusted_speed | 12 | 0.017 | 1.000 |
| SLANT_ROUTE_LEFT | finite_difference | M06_squared_jerk_integral | 19 | 17.833 | 0.732 |
| SLANT_ROUTE_LEFT | finite_difference | M07_directional_efficiency | 19 | 0.000 | 0.932 |
| SLANT_ROUTE_LEFT | finite_difference | M09_peak_centripetal_acceleration | 19 | 0.130 | 0.796 |
| DAGGER_ROUTE_LEFT | sg9 | M01_peak_acceleration | 80 | 0.098 | 0.954 |
| DAGGER_ROUTE_LEFT | sg9 | M02_peak_deceleration | 80 | 0.099 | 0.971 |
| DAGGER_ROUTE_LEFT | sg9 | M03_speed_retention | 80 | 0.003 | 0.993 |
| DAGGER_ROUTE_LEFT | sg9 | M04_reacceleration_s | 36 | 0.000 | 0.796 |
| DAGGER_ROUTE_LEFT | sg9 | M05_curvature_adjusted_speed | 80 | 0.016 | 0.996 |
| DAGGER_ROUTE_LEFT | sg9 | M06_squared_jerk_integral | 80 | 16.674 | 0.809 |
| DAGGER_ROUTE_LEFT | sg9 | M07_directional_efficiency | 80 | 0.000 | 0.999 |
| DAGGER_ROUTE_LEFT | sg9 | M09_peak_centripetal_acceleration | 80 | 0.116 | 0.949 |
| SLANT_ROUTE_LEFT | sg9 | M01_peak_acceleration | 19 | 0.137 | 0.970 |
| SLANT_ROUTE_LEFT | sg9 | M02_peak_deceleration | 19 | 0.000 | — |
| SLANT_ROUTE_LEFT | sg9 | M03_speed_retention | 12 | 0.005 | 0.993 |
| SLANT_ROUTE_LEFT | sg9 | M04_reacceleration_s | 0 | — | — |
| SLANT_ROUTE_LEFT | sg9 | M05_curvature_adjusted_speed | 12 | 0.007 | 1.000 |
| SLANT_ROUTE_LEFT | sg9 | M06_squared_jerk_integral | 19 | 10.545 | 0.695 |
| SLANT_ROUTE_LEFT | sg9 | M07_directional_efficiency | 19 | 0.000 | 1.000 |
| SLANT_ROUTE_LEFT | sg9 | M09_peak_centripetal_acceleration | 19 | 0.141 | 0.912 |

### Recovery status by setting

| Drill | Setting | Status | Attempts |
| --- | --- | --- | --- |
| DAGGER_ROUTE_LEFT | baseline | no_speed_loss | 14 |
| DAGGER_ROUTE_LEFT | baseline | recovered | 39 |
| DAGGER_ROUTE_LEFT | baseline | right_censored | 31 |
| DAGGER_ROUTE_LEFT | earlier | no_speed_loss | 1 |
| DAGGER_ROUTE_LEFT | earlier | recovered | 12 |
| DAGGER_ROUTE_LEFT | earlier | right_censored | 71 |
| DAGGER_ROUTE_LEFT | finite_difference | no_speed_loss | 14 |
| DAGGER_ROUTE_LEFT | finite_difference | recovered | 35 |
| DAGGER_ROUTE_LEFT | finite_difference | right_censored | 35 |
| DAGGER_ROUTE_LEFT | later | no_speed_loss | 64 |
| DAGGER_ROUTE_LEFT | later | recovered | 15 |
| DAGGER_ROUTE_LEFT | later | right_censored | 5 |
| DAGGER_ROUTE_LEFT | narrow | no_speed_loss | 31 |
| DAGGER_ROUTE_LEFT | narrow | recovered | 31 |
| DAGGER_ROUTE_LEFT | narrow | right_censored | 22 |
| DAGGER_ROUTE_LEFT | sg9 | no_speed_loss | 13 |
| DAGGER_ROUTE_LEFT | sg9 | recovered | 40 |
| DAGGER_ROUTE_LEFT | sg9 | right_censored | 31 |
| DAGGER_ROUTE_LEFT | wide | no_speed_loss | 2 |
| DAGGER_ROUTE_LEFT | wide | recovered | 37 |
| DAGGER_ROUTE_LEFT | wide | right_censored | 45 |
| SLANT_ROUTE_LEFT | baseline | low_entry_speed | 7 |
| SLANT_ROUTE_LEFT | baseline | no_speed_loss | 12 |
| SLANT_ROUTE_LEFT | earlier | low_entry_speed | 12 |
| SLANT_ROUTE_LEFT | earlier | no_speed_loss | 7 |
| SLANT_ROUTE_LEFT | finite_difference | low_entry_speed | 7 |
| SLANT_ROUTE_LEFT | finite_difference | no_speed_loss | 12 |
| SLANT_ROUTE_LEFT | later | no_speed_loss | 19 |
| SLANT_ROUTE_LEFT | narrow | low_entry_speed | 1 |
| SLANT_ROUTE_LEFT | narrow | no_speed_loss | 18 |
| SLANT_ROUTE_LEFT | sg9 | low_entry_speed | 7 |
| SLANT_ROUTE_LEFT | sg9 | no_speed_loss | 12 |
| SLANT_ROUTE_LEFT | wide | low_entry_speed | 12 |
| SLANT_ROUTE_LEFT | wide | no_speed_loss | 7 |

The least stable rankings among metrics other than conditional recovery time were:

| Spearman rho | Drill | Alternative | Metric |
| --- | --- | --- | --- |
| 0.444 | SLANT_ROUTE_LEFT | later | M01_peak_acceleration |
| 0.582 | SLANT_ROUTE_LEFT | earlier | M07_directional_efficiency |
| 0.677 | SLANT_ROUTE_LEFT | earlier | M01_peak_acceleration |
| 0.682 | SLANT_ROUTE_LEFT | wide | M01_peak_acceleration |
| 0.695 | SLANT_ROUTE_LEFT | sg9 | M06_squared_jerk_integral |

Use these checks to identify metrics requiring better window annotation or sensitivity reporting before relating them to NFL outcomes. Repeated attempts are summarized at player grain. These comparisons do not validate a metric.
