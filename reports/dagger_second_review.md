# Blinded Dagger phase review

A separate assistant session reviewed the 25 shuffled XY traces with only the PDF packet. Both reviews used approximate frame centers from planar trajectories. The packet emphasizes previously difficult cases. This is an independent AI pass within that packet, with neither a human rater nor a video reference.

| Phase | Compared with second pass | Source marks | Second-pass marks | Paired | Within 4 frames | Near other bend | Median error (frames) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| entry | First visual pass | 25 | 25 | 25 | 25 | 0 | 2.0 |
| entry | 15° detector | 14 | 25 | 14 | 11 | 0 | 3.0 |
| exit | First visual pass | 14 | 21 | 14 | 14 | 0 | 1.0 |
| exit | 15° detector | 14 | 21 | 14 | 12 | 0 | 2.0 |

A possible wrong bend lies more than four frames from the second pass's mark and within four frames of its other mark. Missing phases are counted in source availability and excluded from paired timing.

Before seeing the second marks, I set an exploratory release rule of at least 12 paired exits, at least 75% agreement within four frames, and at most one possible wrong bend in each comparison with the second pass. This decision rule governs this analysis and has no external validation.

Exit review supports opening the 2025 holdout: True.

Discordant trajectories (local file `figures/dagger_second_review_disagreements.png`) show 5 cases with a paired phase more than four frames apart in either comparison.

## Frozen 2025 directional check

Spearman rho was 0.055 across 11 eligible players. The 95% player-bootstrap interval was -0.700 to 0.750. This is a small-sample directional estimate from the previously frozen outcome and feature specification.
