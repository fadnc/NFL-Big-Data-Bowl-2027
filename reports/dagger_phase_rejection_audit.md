# Dagger phase rejection audit

The baseline reproduced all 88 original assignments. The failure table reports the first criterion that eliminates all candidate pairs. Peak support combines the absolute angle and speed floor, which the sensitivity runs vary independently.

| First failed criterion | Attempts |
| --- | --- |
| Opposite signs | 4 |
| Two supported peaks | 59 |

The combined relaxation recovered 3 rejected attempts that none of the four individual changes recovered. 0 rejected attempts were recovered by more than one individual change. These counts depend on the tested settings.

| Setting | Assigned attempts | Unique players | Recovered attempts | Recovered with anchor agreement | Eligible development players | Eligible 2025 players |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline | 25 | 25 | 0 | 0 | 18 | 3 |
| Angle 15 degrees | 50 | 50 | 27 | 24 | 31 | 11 |
| Speed floor 40% | 26 | 26 | 1 | 1 | 19 | 3 |
| Spacing 1.0 to 3.5 s | 25 | 25 | 0 | 0 | 18 | 3 |
| Heading tolerance 25 degrees | 25 | 25 | 0 | 0 | 18 | 3 |
| All four relaxations | 54 | 54 | 31 | 27 | 32 | 14 |

Anchor agreement requires both phases to be within two samples of the seven-sample anchors under both alternate derivative methods. Development and 2025 counts apply the previously defined separation opportunity flag after detection. A 1.0 s spacing permits overlap in the inclusive baseline phase windows and is a coverage diagnostic.

The trajectory panels (local file `figures/dagger_rejected_trajectories.png`) show one recovered attempt per successful individual change, preferring an example with alternate-smoother agreement, and the first unresolved attempt. Entry and exit labels mark the candidate anchors. The panels and agreement counts are descriptive and lack independent route-phase labels.

## Interpretation

The 15-degree setting recovered 27 attempts and left two previously assigned attempts unresolved, increasing the assigned cohort from 25 to 50 players. In the displayed recovery, both anchors fall at opposite bends surrounding the middle leg. The unresolved panel contains a sharper reversal near the end. These example traces are qualitative. The 15-degree setting is the main candidate for broader phase annotation, and the available 2025 coverage supports descriptive analysis.
