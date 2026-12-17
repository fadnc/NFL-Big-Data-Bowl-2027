# Career summary

## Project title and overview

**NFL Big Data Bowl 2027 — Physics-Informed Athletic Performance Research**

This independent quantitative research project tests whether movement in standardized athletic drills transfers to in-game performance. It combines relational validation across more than 23 million records, noise-aware derivative estimation from 10 Hz planar tracking, and player-level validation of a receiver separation outcome. The project separates development gains from an inconclusive later cohort and documents the assumptions needed to translate a tracking feature into a decision.

## Two concise resume bullets

- Audited and linked nine datasets with 23.4 million records using DuckDB and Polars, constructing a temporally valid 401-athlete cohort with 248,874 matched player-plays.
- Implemented eight physics-informed tracking features and tested their utility with player-level bootstraps, chronological validation, and paired model ablation.

## Three recommended resume bullets

- Built a DuckDB and Polars research pipeline over 23.4 million rows, validating relational cardinality and chronological eligibility to link 401 athletes across 815 regular-season games.
- Derived eight planar kinematic features from 10 Hz sensor tracks using Savitzky–Golay filtering, numerical differentiation, and reproducible phase-window rules.
- Evaluated feature transfer with player-level bootstrap intervals, fold-local preprocessing, and paired ridge ablation. Reported development gains alongside a near-zero, high-uncertainty 2025 result.

## Five technical resume bullets

- Audited nine source tables and reconciled player, event, frame, game and player-play grains. Aggregated tracking before joining to prevent Cartesian expansion.
- Established within-player temporal eligibility and position-specific coverage. Recorded unmatched keys, outcome opportunity thresholds and data provenance in Parquet and aggregate reports.
- Implemented smoothing, finite differences, planar curvature and jerk, and an ordered two-turn detector. Compared detector anchors against approximate visual annotations and tracked ambiguity.
- Estimated rank associations and player-bootstrap intervals. Checked sensitivity to analysis windows, outcome summaries, player exclusions, draft class and route opportunity.
- Fit training-mean, ridge and shallow-tree baselines with fold-local preprocessing. Quantified the incremental development error change from a kinematic feature and reported limited evidence of generalization.

## 60-second interview explanation

I wanted to know whether a movement measure from a controlled drill adds information beyond a sprint time. I linked Combine and NFL tracking with DuckDB and Polars and checked keys, time order and missing records before modelling. I then smoothed planar trajectories and identified the exit bend of a standardized route. I measured how much speed a receiver carried through that bend and compared it with first-season separation. Retention improved a development ridge baseline, but the next draft class had only 11 eligible players and showed little association. The transferable skills are signal processing, data integrity, and judging whether an exploratory result survives a time split.

## Three-minute technical explanation

**First minute.** The source has different grains. Combine data include players and balls across event frames. Game tracking includes a stream for each player-play, and play descriptions live at a separate relational grain. I grouped the NFL frames before joining and required each eligible game to occur after a player's last tracked Combine day. Those grain and date checks created a 401-player cohort. The feature study focuses on an 83-player receiver subset with relevant tracked drills.

**Second minute.** The tracking series is sampled at 100 ms. I split gaps, compared finite differences against Savitzky–Golay derivatives, and adopted a seven-sample pilot setting. The Dagger detector identifies opposite turns around the middle segment, allowing ambiguous attempts to remain unassigned. Speed retention compares robust speed summaries at the start and end of an exit window. I used approximate planar visual labels to audit detector timing, including a second blinded AI pass. Human video-linked labels are a next step.

**Third minute.** The outcome is supplied separation at pass release over eligible first-season routes. I reduced repeated plays to one outcome per player, then used draft cohorts to evaluate temporal stability. The development association was around 0.42. Adding the feature to sprint timing lowered pooled ridge MAE from 0.459 to 0.396, but the forward-fold interval included zero. The 2025 correlation was 0.055 across 11 players. This is an example of how I would handle noisy time-series signals, selection effects, and a fragile out-of-time result in any applied quantitative problem.

## Ten likely interview questions

1. **What was the research question?** Whether a pre-competition kinematic feature conveys incremental information about subsequent performance.
2. **How did you control join explosion?** Aggregate NFL frames to player-play grain, verify keys, then join to player-play entries. Keep Combine and NFL frames separate.
3. **Why DuckDB and Polars?** DuckDB expressed large relational checks in SQL. Polars provided projected scans and compact player- and drill-level operations.
4. **Why smooth the signal?** Differentiation magnifies high-frequency position error. Window sensitivity reveals how much derived features depend on preprocessing.
5. **What is speed retention?** The ratio of median speed at the end of an exit window to median speed at its start, with a low-speed denominator guard.
6. **How did you avoid leakage?** Build pre-NFL features from Combine data, group by player, and fit scaling and imputation within training folds. Earlier feature selection still limits development estimates.
7. **What do the bootstrap intervals represent?** Player-level uncertainty conditional on the observed cohort and, for the ablation, the fitted prediction errors.
8. **What happened in 2025?** The frozen directional correlation was 0.055 with a wide interval across 11 players. That result offers limited support for transfer.
9. **What is the biggest source of bias?** Entry depends on usable tracked bends and NFL route opportunity. The resulting cohort differs from the full population.
10. **How would you improve the research?** Validate labels against independent human video review, define an unseen prospective cohort, and control route and coverage mix.

[Verified statistics](STATISTICS.md) · [Research code and execution](FLOW.md)
