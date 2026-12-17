# Research architecture

The pipeline uses explicit data grain and chronological eligibility before deriving movement metrics or inspecting outcomes. Published documentation contains aggregate findings and synthetic diagrams.

```mermaid
flowchart TD
    A["Local CSVs"] --> B["DuckDB schema and key audit"]
    B --> C["Player metadata and Combine results"]
    B --> D["Game metadata and frame streams"]
    D --> E["One tracking stream per player-play"]
    C --> F["Eligible linked player cohort"]
    E --> F
    F --> G["Local Parquet cohorts and coverage"]
    G --> H["Polars receiver windows and outcomes"]
    H --> I["NumPy and SciPy phase metrics"]
    I --> J["Player-level association and scikit-learn evaluation"]
    J --> K["Reports and Kaggle packaging"]
    I -. planned .-> L["Human labels and detector repeatability"]
```

| Layer | Responsibilities |
| --- | --- |
| Source tables | `players`, Combine results and career summaries carry player keys. Combine tracking carries event, entity, player and timestamp fields. NFL tracking and player-play records share game, play and player keys. Games provide season type. |
| Relational validation | Notebook 02 tests primary and foreign keys, reports orphan counts in both directions, compares dates, and aggregates game frames before linking to play rows. Player-level source tables join one-to-one. Frame-to-stream joins are many-to-one. |
| Preprocessing | [tracking.py](../src/preprocessing/tracking.py) splits contiguous timestamp segments, smooths planar positions, and estimates velocity. |
| Feature derivation | [cut_windows.py](../src/features/cut_windows.py) finds turns and phase pairs, preserves uncertainty, and computes eight exploratory kinematic features. |
| Outcomes and evaluation | Notebook 05 builds rookie-season separation observations. Notebooks 06–08 perform player-level association, chronological and cross-class checks, fold-local models, and ablations. |
| Presentation | Notebook 09 draws local figures. Notebook 10 verifies the submission package. The submission builder assembles the appendix from source cells. |

Raw CSVs are read in place. Local Parquet stores cohorts, coverage, windows, annotations and predictions. The outcome pipeline uses observed tracking dates and avoids joining every Combine frame to every NFL frame. All tracked figures in this portfolio are synthetic or conceptual. Existing local plots, row-level outputs, and notebook backups remain in ignored paths. [Execution flow](FLOW.md) · [Publication scope](RESEARCH_STATUS.md#publication-scope)
