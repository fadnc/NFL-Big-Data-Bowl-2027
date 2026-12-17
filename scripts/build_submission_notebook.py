"""Build the public appendix from the executed research cells."""

import json
from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parents[1]
PACKET_ORDER = [62, 79, 50, 87, 8, 32, 9, 48, 14, 10, 16, 4, 33, 17, 51, 64, 74,
                6, 57, 88, 85, 58, 22, 44, 45]


def source(phase, cell=1):
    path = next((ROOT / "notebooks").glob(f"{phase:02}_*.ipynb"))
    book = nbformat.read(path, as_version=4)
    return [item.source for item in book.cells if item.cell_type == "code"][cell - 1]


def portable(code):
    return "\n".join(
        line for line in code.splitlines()
        if not line.startswith(("root = next(", "ROOT = next(", "sys.path.insert(",
                                "from features.cut_windows import", "from preprocessing.tracking import"))
    )


def main():
    review_file = ROOT / "data/interim/dagger_review_marks.json"
    if not review_file.is_file():
        raise SystemExit("The local Dagger review marks are required. See docs/FLOW.md.")
    marks = json.loads(review_file.read_text(encoding="utf-8"))

    def inline_marks(code, symbol):
        prefix = f"{symbol} = json.loads("
        return "\n".join(
            f"{symbol} = {marks[symbol]!r}" if line.startswith(prefix) else line
            for line in code.splitlines()
        )

    nb = nbformat.v4.new_notebook()
    nb.metadata.kernelspec = {"display_name": "Python 3", "language": "python", "name": "python3"}
    nb.cells.append(nbformat.v4.new_markdown_cell(
        "# Through the break\n\nReproduce the WR Dagger analysis from the competition CSVs. "
        "Attach the NFL Big Data Bowl 2027 competition data when running on Kaggle. "
        "The notebook contains the visual annotations as frame numbers. All derived outputs are generated at runtime."
    ))

    def add(heading, *codes):
        nb.cells.append(nbformat.v4.new_markdown_cell("## " + heading))
        nb.cells.extend(nbformat.v4.new_code_cell(portable(code)) for code in codes)

    add("Inputs and output paths", """
from pathlib import Path
import os

kaggle_inputs = Path("/kaggle/input")
if kaggle_inputs.is_dir():
    candidates = sorted(p.parent for p in kaggle_inputs.rglob("combine_tracking.csv")
                        if (p.parent / "player_play.csv").is_file())
    if len(candidates) != 1:
        raise RuntimeError("Attach one copy of the NFL Big Data Bowl 2027 competition data.")
    raw_data = candidates[0]
    root = Path("/kaggle/working")
else:
    project = next(p for p in (Path.cwd(), *Path.cwd().parents)
                   if (p / "data/combine_tracking.csv").is_file())
    raw_data = project / "data"
    root = Path(os.environ.get("NFL_BDB_OUTPUT_DIR", project / ".dist/submission-rehearsal"))

ROOT = root
for folder in ("data/interim", "reports", "figures"):
    (root / folder).mkdir(parents=True, exist_ok=True)
""")
    add("Linked player cohort", source(2, 1).replace(
        'DATA = ROOT / "data"', 'DATA = raw_data'
    ).replace('INTERIM = DATA / "interim"', 'INTERIM = ROOT / "data/interim"'),
        source(2, 2), source(2, 3), """
with duckdb.connect(config={"memory_limit": "3GB", "threads": 2,
                            "temp_directory": str(scratch / f"submission-{uuid4().hex}")}) as db:
    build_sources(db)
    build_cohort(db)
    db.execute(f"COPY (SELECT * FROM cohort ORDER BY nfl_id) TO {literal((INTERIM / 'player_cohort.parquet').as_posix())} (FORMAT PARQUET)")
""")
    transforms = "\n\n".join((ROOT / name).read_text(encoding="utf-8") for name in (
        "src/preprocessing/tracking.py", "src/features/cut_windows.py"
    ))
    add("Combine signal processing and initial phase coverage", transforms,
        source(4).replace('root / "data/combine_tracking.csv"', 'raw_data / "combine_tracking.csv"'),
        source(4, 5), """
windows.sort(*keys).write_parquet(root / "data/interim/dagger_route_phase_windows.parquet")
""")
    add("First-season separation and chronological split",
        source(5).replace("data / filename", "raw_data / filename").replace('data.glob("*.csv")', 'raw_data.glob("*.csv")'),
        source(5, 2).replace('data.glob("*.csv")', 'raw_data.glob("*.csv")'))
    add("Visual labels and detector selection", inline_marks(source(4, 8), "visual_marks"))
    robustness = source(6, 2).replace(
        "review = priority.sample(fraction=1, shuffle=True, seed=20261216).with_row_index(\"packet_case\", offset=1)",
        f"review = pl.DataFrame({{'case': {PACKET_ORDER!r}}}).with_row_index('packet_case', offset=1)"
        ".join(priority, on='case', validate='1:1').sort('packet_case')",
    )
    if "priority.sample" in robustness:
        raise RuntimeError("The review key must retain its recorded case order.")
    add("Development robustness and frozen 2025 comparison", robustness,
        inline_marks(source(6, 3), "second_marks"), source(6, 4))
    add("Cross-cohort models and paired ablation",
        source(7).replace('data / "combine_results.csv"', 'raw_data / "combine_results.csv"'),
        source(8), source(9))
    add("Development-only stress tests", source(8, 2))
    add("Coach-facing movement features", source(9, 2))
    add("Verify the reported cohort and results", """
assert pl.read_parquet(root / "data/interim/player_cohort.parquet").height == 510
assert pl.read_parquet(root / "data/interim/dagger_visual_annotations.parquet").height == 88
assert pl.read_parquet(root / "data/interim/dagger_classical_ml_oof.parquet").height == 186
assert "0.055 across 11" in (root / "reports/dagger_second_review.md").read_text(encoding="utf-8")
assert (root / "figures/submission_dagger_evidence.png").is_file()
print("Reproduced the linked cohort, phase audit, held-out estimate and model comparison.")
""")
    for cell in nb.cells:
        if cell.cell_type == "code":
            compile(cell.source, "<submission notebook>", "exec")
    nbformat.validate(nb)
    nbformat.write(nb, ROOT / "submission/kaggle_reproducibility.ipynb")


if __name__ == "__main__":
    main()
