"""Generate text + per-class CSV reports."""
import os
import pandas as pd
from .analytics import Analytics
from .utils import REPORTS_DIR, CLASS_REPORTS_DIR, ensure_dirs, now_str
from .grade_calculator import GradeCalculator


class Reporter:
    def __init__(self, df: pd.DataFrame):
        ensure_dirs()
        self.df = df
        self.analytics = Analytics(df)

    def generate_summary_report(self) -> str:
        a = self.analytics
        summary = a.summary
        stats = a.overall_stats()
        top = a.top_students(1)
        top_line = (
            f"{top.iloc[0]['Name']} ({top.iloc[0]['Percentage']}%)"
            if not top.empty else "N/A"
        )

        lines = []
        lines.append("=" * 60)
        lines.append("STUDENT PERFORMANCE ANALYTICS - SUMMARY REPORT")
        lines.append("=" * 60)
        lines.append(f"Generated: {now_str()}")
        lines.append(f"Total Students: {summary['StudentID'].nunique()}")
        lines.append(f"Total Records:  {len(self.df)}")
        lines.append(f"Top Student:    {top_line}")
        lines.append(f"Weak Students:  {len(a.weak_students())}")
        lines.append("")
        lines.append("Overall Marks Statistics")
        lines.append("-" * 60)
        for k, v in stats.items():
            lines.append(f"  {k.capitalize():<8}: {v:.2f}")
        lines.append("")
        lines.append("Subject Analysis")
        lines.append("-" * 60)
        lines.append(a.subject_analysis().to_string(index=False))
        lines.append("")
        lines.append(f"Highest Scoring Subject: {a.highest_subject()}")
        lines.append(f"Lowest Scoring Subject:  {a.lowest_subject()}")
        lines.append("")
        lines.append("Class Analysis")
        lines.append("-" * 60)
        lines.append(a.class_analysis().to_string(index=False))
        lines.append("")
        lines.append("Grade Distribution")
        lines.append("-" * 60)
        lines.append(a.grade_distribution().to_string())
        lines.append("")
        lines.append("=" * 60)

        text = "\n".join(lines)
        path = os.path.join(REPORTS_DIR, "summary_report.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path

    def generate_class_reports(self) -> list:
        paths = []
        summary = GradeCalculator.per_student_summary(self.df)
        for cls, group in summary.groupby("Class"):
            safe = cls.replace("-", "").replace(" ", "")
            path = os.path.join(CLASS_REPORTS_DIR, f"class_report_{safe}.csv")
            group.to_csv(path, index=False)
            paths.append(path)
        return paths
