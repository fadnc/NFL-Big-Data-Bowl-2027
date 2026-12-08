# Repository guidance

- Preserve raw competition files and the existing Git setup. Read the source files in place and write generated tables under `data/interim/` or `data/processed/`.
- Audit source fields, keys, units, timestamps, missingness, and linkage cardinality before encoding assumptions.
- Keep fitted preprocessing, imputation, and feature selection within training folds. Record cohort, split, inputs, and settings for every experiment.
- Describe metric candidates as unvalidated until supported by documented evidence. Record whether inputs are directly measured, derived, or proxies.
- Put reusable code in `src/` and use notebooks for exploration and reporting. Keep large outputs and credentials out of Git.
