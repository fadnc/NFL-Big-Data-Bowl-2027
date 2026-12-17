# Kaggle submission package

The official deadline is January 6, 2027 at 23:59 UTC, or January 7 at 5:29 a.m. IST. The judging criteria require readable Markdown, embedded visuals, and an attached public Kaggle Notebook. The writeup limit is 2,000 words and fewer than 10 figures and tables. [Official requirements](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/overview/submission-requirements)

The authorized local package contains the writeup source, three figures, PDF and HTML previews, and a generated notebook. These files use the existing local paths under `submission/` and `figures/`. The public repository documents the results in [the methodology and statistics](../docs/STATISTICS.md).

Create or open the Kaggle Writeup for the entrant's track. Paste the Markdown, upload the figures into their marked positions, and attach the public saved notebook version. Confirm the rendered figure count, visibility, and successful submission in Kaggle.

To rebuild the appendix locally, run `python scripts/build_submission_notebook.py` from the repository root. Executing the built notebook locally writes artifacts under `.dist/submission-rehearsal/` by default.
