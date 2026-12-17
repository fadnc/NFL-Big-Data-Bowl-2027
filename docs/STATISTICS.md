# Verified statistics and interpretation

The portfolio separates source inventory, linked cohort counts, exploratory model results, and future validation. Use the linked reports to inspect denominators and methods.

## Source files

Current local inventory was checked with filesystem byte counts and independent Polars streaming row counts. The original audit captured 2,306,796,939 bytes. The current copy is 2,284,918,525 bytes. The difference is in `player_play.csv` (146,879,042 bytes at the initial audit and 125,000,628 now). Row counts match in all nine files. Equal counts alone do not establish file equivalence. The analyses below are from saved artifacts. [Initial data audit](../reports/initial_data_audit.md)

| File | Rows | Columns in original audit |
| --- | ---: | ---: |
| combine_results.csv | 510 | 18 |
| combine_tracking.csv | 463,189 | 14 |
| game_tracking_2023.csv | 3,665,443 | 12 |
| game_tracking_2024.csv | 7,827,944 | 12 |
| game_tracking_2025.csv | 11,160,903 | 12 |
| games.csv | 1,002 | 7 |
| players.csv | 510 | 10 |
| player_career_successes.csv | 510 | 9 |
| player_play.csv | 314,197 | 64 |
| **Total** | **23,434,208** | |

## Relational and positional coverage

The original audit reported zero exact duplicate records. Combine has 431,094 player frames and 32,095 ball frames. Ball ID tokens overlap player IDs, so `entity_type` filtering precedes athlete linkage. Across all NFL data, 1,750 player-play rows had no matching tracking stream, and 2,497 tracking stream keys had no matching player-play row. Thirteen audited athletes were absent from both NFL files at player grain. Game dates rely on observed timestamps with an unverified timezone. [Initial audit](../reports/initial_data_audit.md) · [Linkage report](../reports/player_linkage_report.md)

| Combine position | Audited players | Eligible linked players | Eligible linked player-plays |
| --- | ---: | ---: | ---: |
| DB | 122 | 96 | 66,887 |
| DL | 118 | 98 | 52,591 |
| OL | 121 | 91 | 86,543 |
| TE | 42 | 33 | 7,510 |
| WR | 107 | 83 | 35,343 |
| **Total** | **510** | **401** | **248,874** |

The saved ledger counts 815 eligible regular-season games and 7,902 eligible player-game pairs. The one-season WR outcome analysis further restricts pass routes and observation count. Candidate outcomes remain subject to who appeared in the tracking release. [Linkage report](../reports/player_linkage_report.md) · [First-season outcome](../reports/wr_outcome_readiness.md)

## Signal and feature results

Across 88 Dagger and 86 Slant attempts, each interval was 100 ms, with 9,282 frames in total. Dagger had 84 initial strongest-turn windows from 80 players. Slant had 19 from 19. The pilot selected seven-sample smoothing, with finite differences and nine-sample smoothing as sensitivity settings. [Signal pilot](../reports/wr_signal_processing.md) · [Cut windows](../reports/wr_cut_windows.md)

Moving from 20° to 15° increased assigned Dagger pairs from 25 to 50. Visual matching within four frames found 19 versus 36 correct pairs. The blinded AI review agreed with the 15° rule on 12 of 14 paired exits from a difficult-case packet. Exit recovery occurred within the window in eight of 50 assigned attempts. Four ended before recovery and 38 had no qualifying post-bend dip. [Visual annotation](../reports/dagger_visual_annotation.md) · [Second pass](../reports/dagger_second_review.md) · [Coach features](../reports/dagger_coach_features.md)

## Statistical and predictive results

| Analysis | Players | Estimate |
| --- | ---: | --- |
| Development Spearman correlation | 31 | 0.421, 95% player-bootstrap interval 0.066 to 0.681 |
| 2023 / 2024 Spearman | 16 / 15 | 0.344 / 0.425, both intervals include zero |
| Frozen 2025 directional check | 11 | 0.055, interval −0.70 to 0.75 |
| Development ridge, timing → timing plus retention | 31 | MAE 0.459 → 0.396 |
| Forward 2024 ridge ablation | 15 | Change in MAE −0.034, paired interval −0.085 to 0.015 |

[Correlations and windows](../reports/dagger_exit_robustness.md) · [Holdout](../reports/dagger_second_review.md) · [Models](../reports/dagger_classical_ml.md) · [Paired ablation](../reports/dagger_ablation.md)

The development feature was selected from six exploratory comparisons. Associations resample players in 5,000 draws. Removing one development player at a time gave ρ between 0.371 and 0.488. Partial rank association fell from 0.429 to 0.302 after accounting for draft class, route opportunity and sprint timing among 29 complete cases. These checks reuse development players and do not establish a causal relationship. Route count is observed after the Combine and was used only for sensitivity analysis. Model imputation and scaling take place inside each fold. The paired ablation intervals condition on saved predictions and omit model-training and feature-selection variability. [Development stress tests](../reports/dagger_development_stress_tests.md)

## Proposed validation

Collect independent human, video-linked labels, measure repeatability with repeated drills, and define a larger forward cohort before testing again. Route and coverage context should be incorporated explicitly in a later protocol. Current observations support a film-review hypothesis with uncertain predictive transfer.
