"""Numerical and tabular academic performance analytics."""
import numpy as np
import pandas as pd

def summary_statistics(df):
    values = df["percentage"].dropna().to_numpy(dtype=float)
    if values.size == 0:
        raise ValueError("No valid marks are available for analysis.")
    return {
        "count": int(values.size),
        "mean": float(np.mean(values)),
        "median": float(np.median(values)),
        "maximum": float(np.max(values)),
        "minimum": float(np.min(values)),
        "standard_deviation": float(np.std(values)),
    }

def student_performance(df):
    return (df.groupby(["roll_number","student_name","department"], as_index=False)
              .agg(average_marks=("percentage","mean"), subjects_attempted=("subject_code","nunique"))
              .sort_values("average_marks", ascending=False))

def subject_performance(df):
    return (df.groupby("subject_name", as_index=False)
              .agg(average_marks=("percentage","mean"), highest_marks=("percentage","max"),
                   lowest_marks=("percentage","min"), student_count=("roll_number","nunique"))
              .sort_values("average_marks", ascending=False))

def grade_distribution(df):
    return (df["grade"].astype("string").fillna("Unassigned")
            .value_counts().rename_axis("grade").reset_index(name="count"))

def attendance_analysis(attendance):
    out=attendance.copy()
    out["attendance_percentage"]=100*out["attended_classes"]/out["total_classes"]
    return out

def academic_insights(df, attendance):
    students=student_performance(df)
    subjects=subject_performance(df)
    att=attendance_analysis(attendance)
    insights=[]
    if not subjects.empty:
        best=subjects.iloc[0]
        insights.append(f"Highest average subject: {best.subject_name} ({best.average_marks:.1f}%).")
    if not students.empty:
        top=students.iloc[0]
        insights.append(f"Top student in this dataset: {top.student_name} ({top.roll_number}) with {top.average_marks:.1f}% average.")
        needs=students[students["average_marks"]<50]
        insights.append(f"Students below 50% average: {len(needs)}.")
    if not att.empty:
        mean_att=att["attendance_percentage"].mean()
        low=int((att["attendance_percentage"]<75).sum())
        insights.append(f"Mean attendance: {mean_att:.1f}%; students below 75%: {low}.")
    return insights

def semester_performance(df):
    return df.groupby("semester",as_index=False).agg(average_marks=("percentage","mean"),
                student_count=("roll_number","nunique")).sort_values("semester")
