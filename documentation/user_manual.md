# User Manual

## 1. Install
Install Python 3.10 or later. Create and activate a virtual environment, then run `pip install -r requirements.txt`.

## 2. Prepare data
Place the three required files in `data/raw/` using the provided column names. Keep roll numbers consistent across all files. Use authorised data only and protect personally identifiable student information.

## 3. Run the dashboard
From the project root run:
`python -m src.main`

The program validates and cleans input, writes cleaned CSVs to `data/processed/`, exports tabular analysis to `outputs/reports/`, and creates `outputs/charts/academic_dashboard.png`.

## 4. Read the results
- Dashboard KPI panel: total students, mean marks and top student.
- Subject chart: compare average percentage by subject.
- Grade chart: count of grades.
- Histogram: marks distribution.
- Attendance chart: compare each student's attendance with the 75% reference.
- Semester line chart: compare average marks by semester.
- Additional charts: subject box plot and student-subject heatmap.

## 5. Run notebooks
Run `jupyter notebook` and open the NumPy and Pandas notebooks in `notebooks/`.

## 6. Troubleshooting
- Missing columns: compare CSV headers with `documentation/data_dictionary.md`.
- Unknown roll number: ensure every marks/attendance roll number exists in students.csv.
- Empty analysis: check whether cleaning removed all records.
- Missing chart dependencies: reinstall `requirements.txt`.
