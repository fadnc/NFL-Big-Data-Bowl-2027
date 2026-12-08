# NFL-Big-Data-Bowl-2027
Can an athlete's movement mechanics during controlled physical exercises predict their future performance in real competitive environments?

## Research objective

Investigate how physics-based and biomechanical movement characteristics derived from nominal 10 Hz NFL Combine tracking relate to regular-season NFL performance. The [roadmap](ROADMAP.md) covers December 8–27, 2026, and the [metric registry](research/metric_registry.md) records the unvalidated candidates.

## Local setup

Use Python 3.11 or newer. From the repository root in PowerShell, run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

Open `notebooks/01_data_audit.ipynb` first. Read the current competition CSVs in place under `data/`. Use `data/raw/` for future raw inputs, `data/interim/` and `data/processed/` for derived datasets, and `data/external/` for supplemental inputs. Verify competition documentation and submission requirements before defining schemas, outcomes, or deliverables.

## Repository layout

- `configs/`, `src/`, `scripts/`, and `tests/` hold configuration, reusable code, entry points, and checks as the study develops.
- `research/`, `notebooks/`, and `experiments/` hold research notes, phase notebooks, and run records.
- `artifacts/`, `figures/`, `reports/`, and `submission/` hold analysis outputs and final deliverables.
