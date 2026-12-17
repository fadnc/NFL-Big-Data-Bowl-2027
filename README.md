# NFL Big Data Bowl 2027 — Physics-Informed Athletic Performance Research

**Ongoing independent competition research** using 10 Hz Combine tracking, first-season NFL outcomes, and player-level temporal validation.

## Research question

Can an athlete's movement mechanics during controlled physical exercises predict their future performance in real competitive environments?

## Research overview

The NFL Big Data Bowl asks how movement during Combine drills relates to regular-season performance. Sprint times measure elapsed time over a prescribed course. Tracking adds the timing and location of braking, turns, and acceleration. This project uses planar kinematics, numerical differentiation, statistical sensitivity checks, and machine learning to test whether those measurements add useful context for evaluators. The current case study links the exit bend of the Dagger Route Left drill to receiver separation at pass release. [Competition overview](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027) · [Research mathematics](docs/MATHEMATICS.md)

| Research stage | Current status |
| --- | --- |
| Source audit and player linkage | Nine files audited. Game and player-play grain, duplicate checks, unmatched streams, and chronological eligibility documented. |
| Signal processing and features | Prototype complete for two receiver drills. Eight planar metrics implemented. Dagger entry and exit reviewed on planar traces. |
| Statistical and predictive evaluation | Development associations, a frozen 2025 directional check, ridge and tree baselines, and paired ablations completed. |
| Current work | Document the evidence and prepare the competition writeup. The submission package was rehearsed locally. |
| Next research | Human video-linked phase labels, repeatability across attempts, and larger forward cohorts with comparable route and coverage contexts. |

[Research status](docs/RESEARCH_STATUS.md) · [Roadmap](ROADMAP.md) · [Career summary](docs/CAREER_SUMMARY.md)

## Dataset and data engineering

**23,434,208 rows across nine CSVs**, counted in the current local copy. The files occupy **2.128 GiB** here. The original audit recorded **2.148 GiB** for a snapshot with the same row counts. The byte difference is isolated to `player_play.csv`. The saved linkage outputs contain **510 audited athletes**, **401 eligible linked athletes (78.6%)**, **248,874 eligible linked player-plays**, and **815 eligible regular-season games**. These are cohort counts from the saved analysis. [Statistics and provenance](docs/STATISTICS.md)

DuckDB audits keys and aggregates game tracking to `(game_id, play_id, nfl_id)` before joining player-play records. This prevents cross-multiplying Combine and NFL frames. Combine player rows link on `(draft_year, nfl_id)` after excluding ball entities. A game must be regular season, in or after the draft year, and observed strictly after the player's last Combine day. Polars handles projected scans and compact player and drill summaries. Parquet stores local intermediates. Coverage checks expose unmatched keys, missing annotations, incomplete schedules, and undocumented timezones. [Architecture](docs/ARCHITECTURE.md) · [Data dictionary](research/data_dictionary.md)

## Research methodology

```mermaid
flowchart LR
    A["Competition CSVs"] --> B["Audit keys and coverage"]
    B --> C["Link player and player-play records"]
    C --> D["Build receiver cohort and first-season target"]
    C --> E["Segment and smooth Combine tracks"]
    E --> F["Detect Dagger bends and derive metrics"]
    D --> G["Player-level validation and baselines"]
    F --> G
    G -. planned .-> H["Human video labels and larger forward evaluation"]
```

## Physics-informed feature engineering

Position and timestamps are provided observations. Speed gradients, curvature and jerk are computed from planar trajectories. The competition provides additional motion fields whose exact processing and units remain uncertain. The prototypes describe motion in source coordinate units, seconds, or dimensionless ratios.

| Candidate | Purpose and implementation |
| --- | --- |
| Peak acceleration | Largest positive speed derivative. Implemented for short-window speed gain. |
| Peak deceleration | Magnitude of the most negative speed derivative. Implemented for sharp braking. |
| Speed retention ratio | Exit reference speed divided by entry reference speed. Implemented and studied as a candidate for NFL separation. |
| Reacceleration time | Time from a post-anchor speed minimum to recovery. Implemented with censoring and no-loss categories. |
| Curvature-adjusted speed | Speed penalized by dimensionless curvature × length. Implemented as an exploratory descriptor of curved motion. |
| Integrated squared jerk | Time integral of squared planar acceleration change. Implemented to describe rapid changes in motion. |
| Directional efficiency | Net displacement divided by traveled distance. Implemented to summarize path geometry. |
| Cut Recovery Index | Proposed composite of recovery magnitude and time. Proxy weights and validation remain open. |
| Centripetal acceleration | Peak normal acceleration from speed and curvature. Implemented as planar kinematics. |
| Momentum Alignment Index | Proposed alignment of motion with an independent intended direction. Proxy reference and mass assumptions remain open. |
| Post-Cut Movement Stability Index | Proposed combination of heading and speed variability. Proxy scaling and validation remain open. |
| Aerial Jump Capture | Proposed airborne-event proxy. Available planar tracks lack a direct airborne reference. |
| Acceleration Asymmetry | Proposed within-player left-versus-right tangential acceleration difference. Requires comparable paired drills and verified directions. |

All candidates remain unvalidated. Planar kinematics provide insufficient evidence for ground reaction forces, traction, limb loading, or airborne events. [Metric registry](research/metric_registry.md) · [Formulas and assumptions](docs/MATHEMATICS.md)

## Preliminary findings

- **Coverage.** The eligible cohort includes 96 DBs, 98 DLs, 91 OLs, 33 TEs, and 83 WRs. The receiver signal pilot covered 174 Dagger and Slant attempts with 100 ms intervals. [Statistics](docs/STATISTICS.md)
- **Phase identification.** A 15° turn threshold assigned both Dagger phases for 50 players versus 25 at 20°. The two anchors were within 0.4 s of approximate visual marks on 36 of 50 and 19 of 25 assigned attempts, respectively. [Annotation audit](reports/dagger_visual_annotation.md)
- **Association.** Exit retention and first-season separation had Spearman ρ = **0.421** on 31 development players. The frozen 2025 check was **0.055** on 11 players with a 95% bootstrap interval of **−0.70 to 0.75**. [Independent review and holdout](reports/dagger_second_review.md)
- **Prediction.** Adding retention to sprint timing reduced pooled development ridge mean absolute error from **0.459 to 0.396** in source units. In the forward 2024 fold, the change was **−0.034**, with a paired interval of **−0.085 to 0.015**. The development players also informed feature selection. [Ablation report](reports/dagger_ablation.md)

## Visual guide

The diagrams use synthetic coordinates or documented workflow structure. Downloadable competition data and individual tracking plots remain local.

![Chronological linkage and cohort filtering diagram](docs/figures/cohort-workflow.svg)

![Synthetic Dagger path with the entry and exit bends](docs/figures/dagger-phases.svg)

![Synthetic velocity trace illustrating the speed-retention window](docs/figures/retention-window.svg)

## Statistical validation strategy

Development uses one outcome per player, the 2023 and 2024 draft classes, and split-local imputation and scaling. A forward fold trains on 2023 and evaluates 2024. The pooled assessment also includes a reverse-time fold. Baselines include a training mean, sprint timing ridge, ridge with retention, and shallow trees. Player bootstrap intervals and paired error ablations accompany window, outcome, route opportunity, and leave-one-player-out checks. The 2025 class was opened once for the frozen directional estimate. It has no role as a fresh holdout for later changes. [Validation details](docs/STATISTICS.md)

## Technology stack

Python, DuckDB SQL, Polars, pandas, Parquet, NumPy, SciPy, scikit-learn, Matplotlib, Jupyter, nbformat, Pillow, and Mistune.

## Repository structure

```text
.
├── README.md, AGENTS.md, ROADMAP.md
├── pyproject.toml, requirements.txt, .gitignore
├── docs/          # Architecture, execution, results, mathematics and portfolio material
├── notebooks/     # Ten numbered research stages
├── src/           # Tracking preprocessing and cut-window features
├── tests/         # Synthetic kinematics and segmentation checks
├── scripts/       # Submission notebook and preview builders
├── research/      # Data dictionary, hypotheses, football notes and metric registry
├── reports/       # Aggregate audit and experimental summaries
└── submission/    # Writeup source and packaging instructions
```

## Reproducibility

Create an environment with Python 3.11 or newer. Run these commands from the repository root in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m jupyterlab
```

Join the competition, review the rules, and obtain the nine CSVs through Kaggle. Place them directly under local `data/` with their original filenames. Run notebooks 01–10 in order and follow the manual-annotation and local submission prerequisites in the execution guide. The synthetic tests run without competition data. [Kaggle data](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data) · [Execution guide](docs/FLOW.md)

## Limitations and future work

The pilot represents selected tracked receivers and one Combine drill. NFL separation depends on coverage, play design, route mix, and playing opportunity. Phase labels came from visual reviews of planar traces, including a blinded second AI pass. Human video-linked annotation and a larger prospectively defined evaluation cohort are the next validation steps. [Research status](docs/RESEARCH_STATUS.md)

**Data attribution.** Michael Lopez, Ally Blake, Tom Bliss, Addison Howard, and Paul Mooney. *NFL Big Data Bowl 2027*, Kaggle, 2026. [Competition citation](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/overview/citation)
