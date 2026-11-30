# Dataset Description and Data Dictionary

All included records are synthetic and generated with a fixed random seed for repeatability.

| File | Grain | Important columns |
|---|---|---|
| students.csv | One row per student | roll_number, student_name, department, course, semester, academic_year, student_type |
| marks.csv | One row per student-subject | roll_number, subject_code, subject_name, semester, marks_obtained, maximum_marks, credits |
| attendance.csv | One row per student-semester | roll_number, semester, total_classes, attended_classes |
| marks_with_quality_issues.csv | Deliberately imperfect sample | Includes missing/out-of-range values and whitespace for cleaning demonstration |

## Cleaning rules
- Remove duplicate records.
- Trim whitespace from identifiers and names.
- Convert numeric columns using safe numeric parsing.
- Exclude missing or out-of-range marks (0 to maximum marks).
- Exclude attendance where total classes are non-positive or attended classes fall outside 0..total.
- Exclude marks/attendance for unknown student roll numbers.
- Preserve valid data; no mean-imputation is used for marks because it could distort academic results.

## Derived fields
- Percentage = marks_obtained / maximum_marks × 100.
- Attendance percentage = attended_classes / total_classes × 100.
- Grade bands: A+ >=90; A >=80; B >=70; C >=60; D >=50; F <50.
