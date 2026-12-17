# Dagger route phase pilot

The same 88 Dagger Route Left attempts were screened independently of the earlier strongest-turn agreement rule. This heuristic identifies a candidate two-bend movement pattern. Route phase labels and physical coordinate units remain unverified.

| Phase | Assigned attempts | Unique players |
| --- | --- | --- |
| entry | 25 | 25 |
| exit | 25 | 25 |
| both | 25 | 25 |

| Status | Attempts |
| --- | --- |
| assigned_pair | 25 |
| no_supported_pair | 63 |

## Rule

Use seven-sample cubic Savitzky–Golay derivatives and the inherited contiguous segment and speed-floor rules. Take local maxima of signed heading changes over 0.4 s, with absolute angle at least 20 degrees and an 11-frame edge guard. Pair opposite signs 1.3–3.5 s apart. Between the turns, require at least three consecutive supported samples within 15 degrees of that interior's median heading. Choose the largest summed turn angle. If a pair within 90% of the top score places either anchor more than two samples away, leave that phase unassigned. This rule is rotation-invariant and does not require assuming the sign convention of the field axes.

Example phase traces (local file `figures/dagger_route_phases.png`) show assigned and unresolved attempts.

## Sensitivity

Baseline windows span ±0.5 s. Alternatives use ±0.4 s or ±0.6 s, shift the center by ±0.2 s, or keep centers fixed while comparing finite differences and nine-sample smoothing. The redetection table independently tests the phase anchors with alternate derivatives. Correlations use paired attempts aggregated to player medians. Recovery time requires recovery under both settings.

| Phase | Alternative | Redetected | Baseline attempts | Median shift (s) | Max shift (s) |
| --- | --- | --- | --- | --- | --- |
| entry | sg9 | 22 | 25 | 0.000 | 0.100 |
| entry | finite_difference | 22 | 25 | 0.100 | 0.100 |
| exit | sg9 | 22 | 25 | 0.000 | 0.100 |
| exit | finite_difference | 24 | 25 | 0.000 | 0.100 |

| Phase | Baseline recovery status | Attempts |
| --- | --- | --- |
| entry | no_speed_loss | 2 |
| entry | recovered | 7 |
| entry | right_censored | 16 |
| exit | no_speed_loss | 17 |
| exit | recovered | 6 |
| exit | right_censored | 2 |

| Phase | Alternative | Metric | Paired players | Spearman rho |
| --- | --- | --- | --- | --- |
| entry | narrow | M01_peak_acceleration | 25 | 0.968 |
| entry | narrow | M02_peak_deceleration | 25 | 0.972 |
| entry | narrow | M03_speed_retention | 25 | 0.941 |
| entry | narrow | M04_reacceleration_s | 5 | 0.884 |
| entry | narrow | M05_curvature_adjusted_speed | 25 | 0.985 |
| entry | narrow | M06_squared_jerk_integral | 25 | 0.976 |
| entry | narrow | M07_directional_efficiency | 25 | 0.987 |
| entry | narrow | M09_peak_centripetal_acceleration | 25 | 1.000 |
| entry | wide | M01_peak_acceleration | 25 | 0.968 |
| entry | wide | M02_peak_deceleration | 25 | 0.994 |
| entry | wide | M03_speed_retention | 25 | 0.946 |
| entry | wide | M04_reacceleration_s | 5 | 0.354 |
| entry | wide | M05_curvature_adjusted_speed | 25 | 0.986 |
| entry | wide | M06_squared_jerk_integral | 25 | 0.969 |
| entry | wide | M07_directional_efficiency | 25 | 0.995 |
| entry | wide | M09_peak_centripetal_acceleration | 25 | 1.000 |
| entry | earlier | M01_peak_acceleration | 25 | 0.923 |
| entry | earlier | M02_peak_deceleration | 25 | 0.994 |
| entry | earlier | M03_speed_retention | 25 | 0.504 |
| entry | earlier | M04_reacceleration_s | 0 | — |
| entry | earlier | M05_curvature_adjusted_speed | 25 | 0.952 |
| entry | earlier | M06_squared_jerk_integral | 25 | 0.875 |
| entry | earlier | M07_directional_efficiency | 25 | 0.945 |
| entry | earlier | M09_peak_centripetal_acceleration | 25 | 1.000 |
| entry | later | M01_peak_acceleration | 25 | 0.965 |
| entry | later | M02_peak_deceleration | 25 | 0.491 |
| entry | later | M03_speed_retention | 25 | 0.762 |
| entry | later | M04_reacceleration_s | 0 | — |
| entry | later | M05_curvature_adjusted_speed | 25 | 0.985 |
| entry | later | M06_squared_jerk_integral | 25 | 0.850 |
| entry | later | M07_directional_efficiency | 25 | 0.869 |
| entry | later | M09_peak_centripetal_acceleration | 25 | 1.000 |
| entry | sg9 | M01_peak_acceleration | 25 | 0.959 |
| entry | sg9 | M02_peak_deceleration | 25 | 0.945 |
| entry | sg9 | M03_speed_retention | 25 | 0.984 |
| entry | sg9 | M04_reacceleration_s | 6 | 0.746 |
| entry | sg9 | M05_curvature_adjusted_speed | 25 | 0.986 |
| entry | sg9 | M06_squared_jerk_integral | 25 | 0.792 |
| entry | sg9 | M07_directional_efficiency | 25 | 0.998 |
| entry | sg9 | M09_peak_centripetal_acceleration | 25 | 0.904 |
| entry | finite_difference | M01_peak_acceleration | 25 | 0.964 |
| entry | finite_difference | M02_peak_deceleration | 25 | 0.888 |
| entry | finite_difference | M03_speed_retention | 25 | 0.982 |
| entry | finite_difference | M04_reacceleration_s | 6 | 0.719 |
| entry | finite_difference | M05_curvature_adjusted_speed | 25 | 0.991 |
| entry | finite_difference | M06_squared_jerk_integral | 25 | 0.853 |
| entry | finite_difference | M07_directional_efficiency | 25 | 0.988 |
| entry | finite_difference | M09_peak_centripetal_acceleration | 25 | 0.925 |
| exit | narrow | M01_peak_acceleration | 25 | 0.937 |
| exit | narrow | M02_peak_deceleration | 25 | 0.919 |
| exit | narrow | M03_speed_retention | 25 | 0.938 |
| exit | narrow | M04_reacceleration_s | 1 | — |
| exit | narrow | M05_curvature_adjusted_speed | 25 | 0.984 |
| exit | narrow | M06_squared_jerk_integral | 25 | 0.942 |
| exit | narrow | M07_directional_efficiency | 25 | 0.984 |
| exit | narrow | M09_peak_centripetal_acceleration | 25 | 1.000 |
| exit | wide | M01_peak_acceleration | 25 | 0.973 |
| exit | wide | M02_peak_deceleration | 25 | 0.972 |
| exit | wide | M03_speed_retention | 25 | 0.972 |
| exit | wide | M04_reacceleration_s | 6 | 0.250 |
| exit | wide | M05_curvature_adjusted_speed | 25 | 0.981 |
| exit | wide | M06_squared_jerk_integral | 25 | 0.967 |
| exit | wide | M07_directional_efficiency | 25 | 0.997 |
| exit | wide | M09_peak_centripetal_acceleration | 25 | 1.000 |
| exit | earlier | M01_peak_acceleration | 25 | 0.842 |
| exit | earlier | M02_peak_deceleration | 25 | 0.948 |
| exit | earlier | M03_speed_retention | 25 | 0.612 |
| exit | earlier | M04_reacceleration_s | 2 | — |
| exit | earlier | M05_curvature_adjusted_speed | 25 | 0.972 |
| exit | earlier | M06_squared_jerk_integral | 25 | 0.851 |
| exit | earlier | M07_directional_efficiency | 25 | 0.865 |
| exit | earlier | M09_peak_centripetal_acceleration | 25 | 0.976 |
| exit | later | M01_peak_acceleration | 25 | 0.954 |
| exit | later | M02_peak_deceleration | 25 | 0.669 |
| exit | later | M03_speed_retention | 25 | 0.806 |
| exit | later | M04_reacceleration_s | 0 | — |
| exit | later | M05_curvature_adjusted_speed | 25 | 0.975 |
| exit | later | M06_squared_jerk_integral | 25 | 0.872 |
| exit | later | M07_directional_efficiency | 25 | 0.699 |
| exit | later | M09_peak_centripetal_acceleration | 25 | 1.000 |
| exit | sg9 | M01_peak_acceleration | 25 | 0.962 |
| exit | sg9 | M02_peak_deceleration | 25 | 0.969 |
| exit | sg9 | M03_speed_retention | 25 | 0.987 |
| exit | sg9 | M04_reacceleration_s | 5 | 0.408 |
| exit | sg9 | M05_curvature_adjusted_speed | 25 | 0.996 |
| exit | sg9 | M06_squared_jerk_integral | 25 | 0.928 |
| exit | sg9 | M07_directional_efficiency | 25 | 0.998 |
| exit | sg9 | M09_peak_centripetal_acceleration | 25 | 0.967 |
| exit | finite_difference | M01_peak_acceleration | 25 | 0.907 |
| exit | finite_difference | M02_peak_deceleration | 25 | 0.852 |
| exit | finite_difference | M03_speed_retention | 25 | 0.971 |
| exit | finite_difference | M04_reacceleration_s | 5 | 0.667 |
| exit | finite_difference | M05_curvature_adjusted_speed | 25 | 0.993 |
| exit | finite_difference | M06_squared_jerk_integral | 25 | 0.854 |
| exit | finite_difference | M07_directional_efficiency | 25 | 0.993 |
| exit | finite_difference | M09_peak_centripetal_acceleration | 25 | 0.922 |

The eight metric definitions and source-unit caveats are inherited from the [cut-window pilot](wr_cut_windows.md). Phase availability is a selection step. Any NFL outcome comparison should report sensitivity to the phase eligibility rule.
