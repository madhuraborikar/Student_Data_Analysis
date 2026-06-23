
# Student Data Analysis

A small Python project for analyzing student performance data, generating summary reports, and producing basic visualizations.

## Features
- Load and preprocess student data from `data/students.csv`.
- Compute descriptive statistics and aggregations via `utils/statistics.py`.
- Generate reports with `report.py` and run analyses with `analysis.py`.
- Produce charts using `utils/visualizer.py` and save outputs to `outputs/`.

## Repository Structure

- `analysis.py` — main analysis script (run ad-hoc data exploration).
- `report.py` — generate text summary report saved to `outputs/summary_report.txt`.
- `requirements.txt` — Python dependencies.
- `data/` — input datasets (e.g. `students.csv`).
- `outputs/` — generated reports and figures.
- `utils/` — helper modules: `data_generator.py`, `statistics.py`, `visualizer.py`.

## Quick Start

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/Scripts/activate  # On Windows use: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the analysis script:

```bash
python analysis.py
```

3. Generate the summary report:

```bash
python report.py
```

4. Outputs are written to the `outputs/` folder.

## Data
Place input CSV files in the `data/` directory. A sample generator is available at `utils/data_generator.py`.

## Notes
- Adjust parameters in `analysis.py` and `report.py` as needed.
- Open issues or improvements can be discussed in the project README or tracked separately.

---
Created/updated automatically by assistant.
