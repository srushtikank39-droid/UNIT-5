# Student Record and Academic Management System – Academic Performance Analytics Dashboard

A beginner-friendly Python analytics extension that imports CSV records, cleans data, calculates academic statistics, explores student and subject performance, and creates a visual dashboard.

> **Dataset notice:** The included records are reproducible synthetic demonstration data, not real student records. Replace them with authorised institutional data before drawing real-world conclusions.

## Technologies
Python, NumPy, Pandas, Matplotlib, Seaborn, Jupyter Notebook.

## Features
- CSV import, schema validation, duplicate removal, missing/out-of-range value handling.
- NumPy mean, median, maximum, minimum and population standard deviation.
- Pandas joins, grouping, aggregation, filtering, sorting and grade assignment.
- Topper list, subject averages, grade distribution, attendance summary and semester trends.
- Dashboard plus subject box plot, student-subject heatmap and attendance comparison.
- CSV reports and data-cleaning log.

## Setup and run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.main
```
Open `outputs/charts/academic_dashboard.png` after execution.

## Notebooks
Open `notebooks/01_numpy_analysis.ipynb` and `notebooks/02_pandas_eda.ipynb` with Jupyter:
```bash
jupyter notebook
```

## Folder structure
- `data/raw/` original demonstration CSVs and an intentionally imperfect cleaning sample
- `data/processed/` generated cleaned CSVs
- `src/` reusable processing, analytics and dashboard modules
- `notebooks/` NumPy and Pandas practical notebooks
- `outputs/charts/` charts and dashboard
- `outputs/reports/` CSV summaries and text reports
- `documentation/` report, algorithms, pseudocode, flowcharts, user manual and viva
- `tests/` automated tests

## Grade bands used for demonstration
A+ >= 90, A >= 80, B >= 70, C >= 60, D >= 50, F < 50. The assignment does not prescribe a grading scale; confirm the institutional scale before using actual records.

## Testing
Run `python -m unittest discover -s tests -v`. See `outputs/reports/TEST_REPORT.md`.

## GitHub
```bash
git init
git add .
git commit -m "Add academic performance analytics dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/student-academic-analytics-dashboard.git
git push -u origin main
```

## Limitations and future improvements
The demonstration data covers one academic-year snapshot and synthetic semester values. Future work could add authenticated roles, database storage, institution-specific grading rules, more historical terms, and a live web dashboard.
