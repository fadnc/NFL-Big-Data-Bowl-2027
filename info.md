# NFL Big Data Bowl 2027 project brief

**We found a repeatable way to locate the two bends in the Combine Dagger drill. Exit speed retention showed a positive relationship with first-season NFL separation in development, but the 2025 check did not corroborate it.** The metric is best presented as a cue for film review.

## What we found

| Area | Finding |
| --- | --- |
| Data and cohort | We audited nine CSVs with 23.4 million rows. The linked regular-season cohort had 401 of 510 players, including 83 wide receivers. [Linkage report](reports/player_linkage_report.md) |
| Tracking and drill selection | The 174 WR attempts across Dagger and Slant had regular 100 ms samples. Dagger gave much better turn coverage than Slant. Seven-sample cubic smoothing was the pilot default. [Signal processing](reports/wr_signal_processing.md) · [Cut-window pilot](reports/wr_cut_windows.md) |
| Dagger entry and exit | Lowering the turn threshold from 20° to 15° increased two-bend assignments from 25 to 50 players. Both detected bends landed within 0.4 s of the visual marks on 36 attempts with the 15° rule versus 19 with the 20° rule. A second AI review agreed with the 15° detector on 12 of 14 paired exits within the same tolerance. [Visual annotation](reports/dagger_visual_annotation.md) · [Second review](reports/dagger_second_review.md) |
| NFL separation | Exit speed retention had Spearman ρ = **0.42** among 31 development players. The frozen 2025 check yielded **0.055** among 11 players, with a 95% bootstrap interval of **−0.70 to 0.75**. [Development checks](reports/dagger_exit_robustness.md) · [2025 result](reports/dagger_second_review.md) |
| Prediction | Adding retention to sprint timing lowered development ridge MAE from **0.459 to 0.396**. The forward 2024 check improved by 0.034 source units, with a paired interval that included zero. [Model comparison](reports/dagger_classical_ml.md) · [Ablation](reports/dagger_ablation.md) |

## What’s outstanding

- **Submission.** The writeup, three figures, and reproducibility notebook are packaged, and a fresh local run from the competition CSVs reproduced the main results. Track selection, notebook publication, and attachment to the Kaggle writeup are pending. [Submission guide](submission/README.md) · [PDF preview](submission/writeup_preview.pdf)
- **Research validation.** The visual phase labels lack a human or video reference. The small 2025 sample leaves substantial uncertainty, and route mix, coverage, and opportunity could affect separation. These are limitations to disclose in the submission.
