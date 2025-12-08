# Repository Guidelines

## Project Structure & Module Organization
Working tree is intentionally flat:
```
.
├── artist_pandas.py
├── artist_pandas.ipynb / artist_pandas.html / artist_pandas.mp4
├── spotify_artist_analysis.py
└── simulated_spotify_artists.csv
```
- `spotify_artist_analysis.py` is the canonical pipeline for EDA and PCA; keep its functions import-safe and let it emit derived files such as `spotify_pca_results.csv` into the same folder.
- `artist_pandas.py` plus the notebook/HTML/MP4 exports capture exploratory narratives—treat them as references and keep presentation artifacts in sync with the script logic.
- `simulated_spotify_artists.csv` is the single source of truth; version replacements, name new datasets with a clear prefix (for example, `spotify_*.csv`), and store bulky artifacts inside an `outputs/` directory tracked by `.gitignore`.

## Build, Test, and Development Commands
- `python3 -m venv .venv && source .venv/bin/activate` — creates an isolated interpreter so pandas, scikit-learn, and matplotlib pins stay reproducible across contributors.
- `python3 -m pip install numpy pandas scikit-learn matplotlib seaborn jupyter` — installs every dependency the scripts import; update the command (and future `requirements.txt`) whenever you add new packages.
- `python3 spotify_artist_analysis.py` — runs the end-to-end pipeline, printing descriptive stats and saving refreshed PCA results.
- `jupyter lab artist_pandas.ipynb` — launches the storytelling notebook; re-export HTML/MP4 after major edits so stakeholders can review without Jupyter.

## Coding Style & Naming Conventions
- Follow PEP 8 conventions: four-space indentation, `snake_case` symbols, and uppercase constants like `DATA_PATH` when pointing to shared locations.
- Wrap reusable logic in functions or lightweight classes, document them with short docstrings, and use f-strings for log-style output instead of concatenation.
- Replace hard-coded absolute paths with `Path(__file__).parent` (or an env var) so both scripts and notebooks stay portable between machines.

## Testing Guidelines
- There is no automated suite yet; as you add reusable transforms, create a `tests/` package that mirrors the module layout.
- Use `pytest` with files named `test_<module>.py`, and assert data-shape or PCA-invariant expectations (row counts, variance ratios) to catch regressions.
- Run `python3 -m pytest -q` locally before opening a PR and aim for ~80% coverage on core transformation functions.

## Commit & Pull Request Guidelines
- Git history is absent for this folder, so adopt Conventional Commit headers (`feat:`, `fix:`, `chore:`) plus a concise imperative summary to telegraph intent.
- Each PR should explain the analysis change, call out regenerated artifacts (e.g., new snippet from `spotify_pca_results.csv` or updated plot screenshot), and link to the tracking issue or task.
- Keep diffs focused—separate data-only refreshes from code refactors—and update AGENTS.md/README whenever structure, tooling, or workflows evolve.

## Data & Configuration Tips
- Commit only synthetic or shareable CSVs; for sensitive replacements, add them to `.gitignore` and document how to fetch them in a secure channel.
- Scripts currently reference `/Users/.../Downloads/music data projects`; refactor to a relative `Path("data")` or a `DATA_PATH` environment variable so collaborators do not need to edit source files.
- Store heavy exports (MP4s, derived CSVs, figures) in an `outputs/` folder to prevent bloating future git history while keeping reproducibility notes in the repo.
