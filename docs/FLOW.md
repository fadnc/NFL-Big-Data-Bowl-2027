# Execute the research in order

Run the notebooks from the repository root or `notebooks/`. Install the dependencies and place the nine authorized competition CSVs directly under `data/`. Stages 01–02 scan full game tracking files. Use the synthetic tests for a data-free check. [Environment and data setup](../README.md#reproducibility)

| Order | Purpose and required inputs | Method and generated outputs | State |
| --- | --- | --- | --- |
| [01 Audit](../notebooks/01_data_audit.ipynb) | Raw CSVs | Recursive inventory, schema profiles, exact duplicate counts, key candidates, field availability and cadence. The saved [aggregate report](../reports/initial_data_audit.md) records the original run. | Complete |
| [02 Linkage](../notebooks/02_player_linkage.ipynb) | Raw CSVs, informed by 01 | DuckDB stream aggregation and key checks. Writes local player cohort, drill coverage and linkage-summary Parquet, report and plots. | Complete |
| [03 Signals](../notebooks/03_signal_processing.ipynb) | 02 cohort and Combine tracking | Compare finite differences with cubic Savitzky–Golay derivative estimates. Writes a report and local figure. | Pilot complete |
| [04 Features, initial cells](../notebooks/04_physics_features.ipynb) | 02 cohort and Combine tracking | Recompute signal inputs, detect provisional turns and run paired-phase sensitivity. Stop after the baseline phase coverage cell to produce `dagger_route_phase_windows.parquet` for 05. | Pilot complete |
| [05 Outcomes](../notebooks/05_targets_and_splits.ipynb) | 02 cohort, 04 baseline windows, game tracking and player-play data | Link eligible draft-year player-plays and aggregate release separation. Writes `wr_first_season_separation.parquet` and coverage report. | Complete |
| [04 Features, final cells](../notebooks/04_physics_features.ipynb) | 04 baseline, 05 outcome coverage and authorized first-pass labels | Audit rejection criteria, compare thresholds against approximate visual labels, and write local attempt metrics and annotations. | Pilot complete |
| [06 Statistics](../notebooks/06_statistical_validation.ipynb) | 04 annotations and metrics, 05 outcomes, authorized second-pass labels | Player bootstrap, robustness checks, blinded comparison and frozen directional check. Writes review artifacts and reports. | Exploratory validation complete |
| [07 Models](../notebooks/07_classical_ml.ipynb) | 04 metrics, 05 outcomes and Combine times | Player-level cross-class baselines, fixed ridge and shallow trees. Writes one out-of-fold prediction per player and model. | Feasibility complete |
| [08 Ablation](../notebooks/08_ablation_studies.ipynb) | 04 metrics, 05 outcomes and 07 predictions | Paired error bootstrap, opportunity subsets and development-only stress tests. Writes aggregate reports and local ablation Parquet. | Complete |
| [09 Figures](../notebooks/09_visualization.ipynb) | 04 anchors, 07 predictions, 08 ablation and raw Combine tracks | Draw model comparisons and film-review examples. Writes local submission plots. | Complete |
| [10 Submission](../notebooks/10_submission.ipynb) | Local figures, writeup, rendered previews and a standalone rehearsal | Verify notebook, results, word and exhibit limits, then package a local archive. | Locally rehearsed |

## Investigator annotations

The recorded visual labels are a local input at `data/interim/dagger_review_marks.json`. The public checkout excludes the attempt-level label file. It contains `visual_marks`, an array of 88 entry/exit frame pairs in the attempt order printed by notebook 04, and `second_marks`, an array of 25 packet number/entry/exit triples for notebook 06. Frames are zero-based. Use JSON null for an uncertain phase. Authorized researchers can reproduce the detector with their own blinded review. A new review may change exact agreement estimates and the selected angles. The appendix builder uses the original packet ordering for the recorded study.

## Re-run the competition package locally

Run `python scripts/build_submission_notebook.py` with authorized labels present. Execute the generated local notebook from competition CSVs to produce a separate rehearsal under `.dist/submission-rehearsal/` or the directory specified by `NFL_BDB_OUTPUT_DIR`. To render a local HTML preview, run `python scripts/render_submission_preview.py` after notebook 09 produces the three writeup figures. Print the HTML to PDF before running notebook 10. [Submission guide](../submission/README.md)
