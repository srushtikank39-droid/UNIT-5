"""Create a multi-panel academic dashboard and individual visualizations."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from .analytics import student_performance, subject_performance, grade_distribution, attendance_analysis, semester_performance

def create_dashboard(df, attendance, output_dir):
    output_dir=Path(output_dir); output_dir.mkdir(parents=True,exist_ok=True)
    sns.set_theme(style="whitegrid")
    students=student_performance(df); subjects=subject_performance(df)
    grades=grade_distribution(df); att=attendance_analysis(attendance)
    semesters=semester_performance(df)
    fig,axes=plt.subplots(2,3,figsize=(17,10))
    fig.suptitle("Student Academic Performance Dashboard",fontsize=19,fontweight="bold")
    # KPI panel
    ax=axes[0,0]; ax.axis("off")
    avg=df["percentage"].mean() if len(df) else 0
    top=students.iloc[0] if len(students) else None
    mean_att = att["attendance_percentage"].mean() if len(att) else 0
    kpi=f"Students\n{df.roll_number.nunique()}\n\nMean marks\n{avg:.1f}%\n\nMean attendance\n{mean_att:.1f}%\n\nTop scorer\n{top.student_name if top is not None else 'N/A'}"
    ax.text(.5,.5,kpi,ha="center",va="center",fontsize=15,bbox=dict(boxstyle="round,pad=1",fc="#edf4fb",ec="#4776a8"))
    sns.barplot(data=subjects,x="average_marks",y="subject_name",ax=axes[0,1],color="#4C78A8")
    axes[0,1].set_title("Average by Subject"); axes[0,1].set_xlabel("Average (%)"); axes[0,1].set_ylabel("")
    sns.countplot(data=df,x="grade",order=["F","D","C","B","A","A+"],ax=axes[0,2],color="#72A0C1")
    axes[0,2].set_title("Grade Distribution"); axes[0,2].set_xlabel("Grade")
    sns.histplot(data=df,x="percentage",bins=10,kde=True,ax=axes[1,0],color="#72A0C1")
    axes[1,0].set_title("Marks Distribution"); axes[1,0].set_xlabel("Marks (%)")
    sns.scatterplot(x=att["attendance_percentage"],y=range(len(att)),ax=axes[1,1],s=55,color="#4C78A8")
    axes[1,1].axvline(75,linestyle="--",label="75% reference"); axes[1,1].legend()
    axes[1,1].set_title("Attendance by Student"); axes[1,1].set_xlabel("Attendance (%)"); axes[1,1].set_ylabel("Student record")
    axes[1,1].set_yticks([])
    sns.lineplot(data=semesters,x="semester",y="average_marks",marker="o",ax=axes[1,2],color="#4C78A8")
    axes[1,2].set_title("Semester Performance Trend"); axes[1,2].set_ylabel("Average (%)")
    fig.tight_layout(rect=[0,0,1,.95])
    path=output_dir/"academic_dashboard.png"; fig.savefig(path,dpi=160,bbox_inches="tight"); plt.close(fig)
    # Individual plots required by brief
    fig,ax=plt.subplots(figsize=(9,5)); sns.boxplot(data=df,x="subject_name",y="percentage",ax=ax,color="#72A0C1")
    ax.tick_params(axis="x",rotation=25); ax.set_title("Subject-wise Marks Box Plot"); fig.tight_layout()
    fig.savefig(output_dir/"subject_boxplot.png",dpi=150); plt.close(fig)
    pivot=df.pivot_table(index="student_name",columns="subject_name",values="percentage",aggfunc="mean")
    fig,ax=plt.subplots(figsize=(10,9)); sns.heatmap(pivot,cmap="YlGnBu",ax=ax)
    ax.set_title("Student-Subject Performance Heatmap"); fig.tight_layout()
    fig.savefig(output_dir/"performance_heatmap.png",dpi=150); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5)); sns.barplot(data=att,x="roll_number",y="attendance_percentage",ax=ax,color="#72A0C1")
    ax.axhline(75,linestyle="--"); ax.tick_params(axis="x",rotation=90); ax.set_title("Attendance Comparison"); fig.tight_layout()
    fig.savefig(output_dir/"attendance_comparison.png",dpi=150); plt.close(fig)
    grade_counts=df["grade"].astype("string").value_counts().sort_index()
    fig,ax=plt.subplots(figsize=(7,5)); ax.pie(grade_counts.values,labels=grade_counts.index,autopct="%1.1f%%",startangle=90)
    ax.set_title("Grade Distribution (Pie Chart)"); fig.tight_layout()
    fig.savefig(output_dir/"grade_distribution_pie.png",dpi=150); plt.close(fig)
    return path
