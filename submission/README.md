# Kaggle submission package

The official deadline is January 6, 2027 at 23:59 UTC, or January 7 at 5:29 a.m. IST. The judging criteria require readable Markdown, embedded visuals, and an attached public Kaggle Notebook. The writeup limit is 2,000 words and fewer than 10 figures and tables. [Official requirements](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/overview/submission-requirements)

- [Writeup](writeup.md) supplies the report text and three figure placements.
- [PDF preview](writeup_preview.pdf) and [offline HTML preview](writeup_preview.html) show the report with compact, captioned figures.
- [Reproducibility notebook](kaggle_reproducibility.ipynb) builds the core results from the attached competition CSVs. Use the Kaggle CPU runtime.
- [Trajectory comparison](../figures/dagger_visual_annotation.png), [coverage and model comparison](../figures/submission_dagger_evidence.png), and [coach film-review example](../figures/dagger_coach_features.png) are the three images for the Kaggle writeup.

Create or open the Kaggle Writeup for the entrant's track. Paste the Markdown, upload the figures into their marked positions, and attach the public saved notebook version. Confirm the rendered figure count, visibility, and successful submission in Kaggle.

To rebuild the appendix locally, run `python scripts/build_submission_notebook.py` from the repository root. Executing the built notebook locally writes artifacts under `.dist/submission-rehearsal/` by default.
