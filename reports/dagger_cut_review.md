# Dagger cut-window review

Frozen inputs are the 88 strict-cohort Dagger Route Left attempts and the cut-window pilot settings. The screening rule retains an attempt when both alternate smoothers detect a turn within two samples (0.2 s) of its SG 7 anchor. This tolerance was chosen for this pilot as one perturbation step in the window sensitivity study. No NFL outcome was accessed. Reasons and attempt keys are retained in the local Parquet.

| Review status | Attempts |
| --- | --- |
| alternate_missing | 1 |
| anchor_disagreement | 5 |
| no_baseline_turn | 4 |
| retained_by_agreement_rule | 78 |

| Maximum shift (samples) | Retained attempts | Unique retained players |
| --- | --- | --- |
| 1 | 76 | 73 |
| 2 | 78 | 75 |
| 3 | 78 | 75 |

[Flagged trajectory panels](../figures/dagger_cut_review.png) show the SG 7 baseline window and candidate centers from the other smoothers on the same position trace. Missing markers indicate no qualifying alternate anchor.

| Figure case | Player ID | Finite-difference shift (s) | SG 9 shift (s) |
| --- | --- | --- | --- |
| 1 | 59278 | — | — |
| 2 | 57606 | 1.800 | 0.100 |
| 3 | 57277 | 2.000 | 0.100 |
| 4 | 57263 | 1.700 | 0.000 |
| 5 | 55934 | 1.800 | 1.800 |
| 6 | 56042 | 0.100 | 2.100 |

Treat the retained group as an agreement-screened subset. Agreement cannot establish the intended route break. Keep excluded attempts in the audit and compare coverage and findings with the unscreened 84-attempt baseline before any outcome analysis. Do not choose a window or cutoff based on its NFL association.

## Visual interpretation

In all five disagreement panels, the alternative centers fall on different bends bracketing the diagonal segment. In the sixth panel, both alternate detectors miss the angle and speed criteria. The agreement screen measures repeatability across smoothers but does not distinguish entry into the diagonal from exit. Use an explicitly defined entry or exit phase before interpreting any feature as describing the same maneuver across players.
