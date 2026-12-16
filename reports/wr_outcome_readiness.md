# First-season WR separation and validation split

The candidate outcome is the mean supplied separation_at_pass_forward for each WR in their draft-year NFL regular season. Only non-nullified offensive plays with WR or SLOT_WR alignment, matched player tracking, a supplied route label, and finite nonnegative separation contribute. A game must occur on an observed tracking date after the player's last Combine day. No target restriction is imposed. The median is retained as a descriptive sensitivity measure. Units, the reference defender, timing conventions and the missingness mechanism remain unverified.

The first season gives each draft cohort one season of potential follow-up. Team schedules, injuries, playing time and tracking coverage still create unequal observation counts. Use 20 observed plays as a provisional opportunity floor, and show coverage at 1, 10, 20 and 40. Players below the floor stay in the coverage ledger. No missing outcome is imputed.

| Draft year | Split | WRs | Both Dagger phases | At least 20 separation observations | Both + 20 | Median observations |
| --- | --- | --- | --- | --- | --- | --- |
| 2023 | development | 32 | 12 | 29 | 10 | 186.0 |
| 2024 | development | 28 | 10 | 21 | 8 | 142.0 |
| 2025 | held_out_2025 | 23 | 3 | 20 | 3 | 160.0 |

| Minimum observations | Draft year | WRs meeting minimum | Also have both phases |
| --- | --- | --- | --- |
| 1 | 2023 | 30 | 11 |
| 1 | 2024 | 27 | 10 |
| 1 | 2025 | 23 | 3 |
| 10 | 2023 | 29 | 10 |
| 10 | 2024 | 23 | 9 |
| 10 | 2025 | 22 | 3 |
| 20 | 2023 | 29 | 10 |
| 20 | 2024 | 21 | 8 |
| 20 | 2025 | 20 | 3 |
| 40 | 2023 | 27 | 10 |
| 40 | 2024 | 20 | 8 |
| 40 | 2025 | 17 | 3 |

Freeze player grouping at nfl_id. The 2023 and 2024 draft classes form development and 2025 is the chronological holdout. A player contributes one outcome row. Any later tuning or imputation belongs inside player-grouped development resampling. Holdout outcomes must stay out of tuning. No performance scores, associations, or holdout outcome values are reported here.

The Dagger phase screen and observation floor compound selection. The resulting sample is a feasibility cohort. Interpret coverage before fitting models and keep waveform and timing choices frozen when estimating NFL associations.
