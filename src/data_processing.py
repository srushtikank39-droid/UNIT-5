"""Load, validate, clean, and combine the academic CSV datasets."""
from pathlib import Path
import pandas as pd

REQUIRED = {
    "students": {"roll_number", "student_name", "department", "course", "semester", "academic_year", "student_type"},
    "marks": {"roll_number", "subject_code", "subject_name", "semester", "academic_year", "marks_obtained", "maximum_marks", "credits"},
    "attendance": {"roll_number", "semester", "academic_year", "total_classes", "attended_classes"},
}

def load_datasets(data_dir):
    data_dir = Path(data_dir)
    frames = {name: pd.read_csv(data_dir / f"{name}.csv") for name in REQUIRED}
    return frames

def clean_datasets(frames):
    """Return cleaned copies and a compact data-quality log."""
    clean = {k: v.copy() for k, v in frames.items()}
    log = []
    for name, required in REQUIRED.items():
        missing = required - set(clean[name].columns)
        if missing:
            raise ValueError(f"{name}.csv is missing columns: {sorted(missing)}")
        before = len(clean[name])
        clean[name] = clean[name].drop_duplicates()
        log.append(f"{name}: removed {before-len(clean[name])} duplicate row(s)")
    s, m, a = clean["students"], clean["marks"], clean["attendance"]
    for df in (s, m, a):
        df["roll_number"] = df["roll_number"].astype("string").str.strip()
        df["academic_year"] = df["academic_year"].astype("string").str.strip()
    s["student_name"] = s["student_name"].astype("string").str.strip()
    s["department"] = s["department"].astype("string").str.strip()
    m["subject_name"] = m["subject_name"].astype("string").str.strip()
    m["marks_obtained"] = pd.to_numeric(m["marks_obtained"], errors="coerce")
    m["maximum_marks"] = pd.to_numeric(m["maximum_marks"], errors="coerce")
    a["total_classes"] = pd.to_numeric(a["total_classes"], errors="coerce")
    a["attended_classes"] = pd.to_numeric(a["attended_classes"], errors="coerce")
    invalid_marks = m["marks_obtained"].isna() | m["maximum_marks"].isna() | (m["marks_obtained"] < 0) | (m["marks_obtained"] > m["maximum_marks"]) | (m["maximum_marks"] <= 0)
    invalid_att = a["total_classes"].isna() | a["attended_classes"].isna() | (a["total_classes"] <= 0) | (a["attended_classes"] < 0) | (a["attended_classes"] > a["total_classes"])
    invalid_students = s["roll_number"].isna() | (s["roll_number"] == "") | s["student_name"].isna() | (s["student_name"] == "")
    log.append(f"marks: removed {int(invalid_marks.sum())} row(s) with missing/out-of-range marks")
    log.append(f"attendance: removed {int(invalid_att.sum())} row(s) with invalid counts")
    log.append(f"students: removed {int(invalid_students.sum())} row(s) with missing identifiers/names")
    clean["marks"] = m.loc[~invalid_marks].copy()
    clean["attendance"] = a.loc[~invalid_att].copy()
    clean["students"] = s.loc[~invalid_students].copy()
    valid_rolls = set(clean["students"]["roll_number"])
    for name in ("marks", "attendance"):
        before = len(clean[name])
        clean[name] = clean[name][clean[name]["roll_number"].isin(valid_rolls)].copy()
        log.append(f"{name}: removed {before-len(clean[name])} row(s) without a matching student")
    return clean, log

def build_analysis_frame(clean):
    """Join marks to student details and attach calculated percentages and grades."""
    df = clean["marks"].merge(clean["students"], on="roll_number", how="inner", suffixes=("", "_student"))
    df["percentage"] = 100 * df["marks_obtained"] / df["maximum_marks"]
    df["grade"] = pd.cut(df["percentage"], bins=[-0.001, 49.999, 59.999, 69.999, 79.999, 89.999, 100],
                         labels=["F","D","C","B","A","A+"], include_lowest=True)
    return df
