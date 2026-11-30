"""Run analytics and generate a dashboard from the supplied CSV files."""
from pathlib import Path
import pandas as pd
from .data_processing import load_datasets, clean_datasets, build_analysis_frame
from .analytics import summary_statistics, student_performance, subject_performance, grade_distribution, attendance_analysis, academic_insights
from .dashboard import create_dashboard

ROOT=Path(__file__).resolve().parents[1]
def main():
    raw=load_datasets(ROOT/"data/raw")
    clean,log=clean_datasets(raw)
    (ROOT/"data/processed").mkdir(parents=True,exist_ok=True)
    for name,frame in clean.items(): frame.to_csv(ROOT/"data/processed"/f"{name}_cleaned.csv",index=False)
    df=build_analysis_frame(clean)
    att=attendance_analysis(clean["attendance"])
    out=ROOT/"outputs/reports"; out.mkdir(parents=True,exist_ok=True)
    stats=summary_statistics(df)
    student_performance(df).to_csv(out/"student_performance.csv",index=False)
    subject_performance(df).to_csv(out/"subject_performance.csv",index=False)
    grade_distribution(df).to_csv(out/"grade_distribution.csv",index=False)
    att.to_csv(out/"attendance_analysis.csv",index=False)
    with open(out/"data_cleaning_report.txt","w",encoding="utf-8") as f: f.write("\n".join(log))
    with open(out/"academic_insights.txt","w",encoding="utf-8") as f: f.write("\n".join(academic_insights(df,clean["attendance"])))
    dashboard=create_dashboard(df,clean["attendance"],ROOT/"outputs/charts")
    print("ACADEMIC ANALYTICS COMPLETED")
    print(f"Students: {df.roll_number.nunique()} | Records: {len(df)}")
    print("Summary statistics:")
    for key,value in stats.items(): print(f"  {key}: {value:.2f}" if isinstance(value,float) else f"  {key}: {value}")
    print(f"Dashboard: {dashboard}")
    print("Reports: outputs/reports/")
if __name__=="__main__": main()
