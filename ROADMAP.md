# Research roadmap

December 8–27, 2026. Adjust downstream work if source coverage or competition requirements constrain the analysis.

| Date | Research phase | Work |
| --- | --- | --- |
| Dec 8 | Competition data audit | Inventory source files and record provenance and access constraints. |
| Dec 9 | Competition data audit | Audit keys, units, timestamps, cadence, missingness, and duplicates. |
| Dec 10 | Player linkage and cohort definition | Identify available linking fields and check uniqueness and join cardinality. |
| Dec 11 | Player linkage and cohort definition | Review unmatched and ambiguous records and document the eligible cohort. |
| Dec 12 | Tracking signal processing | Inspect time gaps, coordinate conventions, and movement windows. |
| Dec 13 | Tracking signal processing | Compare smoothing and finite-difference settings with sensitivity checks. |
| Dec 14 | Physics-based feature engineering | Specify feature formulas, units, window rules, and missing-value behavior. |
| Dec 15 | Physics-based feature engineering | Prototype metric calculations and check trajectories for numerical artifacts. |
| Dec 16 | Performance outcomes and validation splits | Verify outcome timing, opportunity measures, and candidate target definitions. |
| Dec 17 | Performance outcomes and validation splits | Freeze linkage rules, baselines, and player-grouped validation splits. Use a chronological holdout if supported. |
| Dec 18 | Statistical validation | Assess within-player repeatability where repeated observations are available. |
| Dec 19 | Statistical validation | Estimate associations and uncertainty with position and opportunity considered. |
| Dec 20 | Classical machine learning | Fit simple baseline models using fold-local preprocessing. |
| Dec 21 | Classical machine learning | Compare regularized and tree-based models under the same evaluation design. |
| Dec 22 | Ablation and sensitivity studies | Ablate feature families on fixed splits and compare against baselines. |
| Dec 23 | Ablation and sensitivity studies | Check sensitivity to windowing, smoothing, linkage, and cohort choices. |
| Dec 24 | Visualization and interpretation | Prepare trajectory and cohort coverage figures. |
| Dec 25 | Visualization and interpretation | Prepare model comparison figures and document uncertainty and limitations. |
| Dec 26 | Final submission review | Reproduce key outputs from documented inputs and verify submission instructions. |
| Dec 27 | Final submission review | Assemble final deliverables and submit through the verified competition channel. |
