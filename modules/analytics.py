"""Analytics computations on the student dataset."""
import numpy as np
import pandas as pd
from .grade_calculator import GradeCalculator


class Analytics:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.summary = GradeCalculator.per_student_summary(self.df)

    def top_students(self, n: int = 10) -> pd.DataFrame:
        return self.summary.head(n)

    def weak_students(self) -> pd.DataFrame:
        return self.summary[self.summary["Percentage"] < 50].reset_index(drop=True)

    def subject_analysis(self) -> pd.DataFrame:
        if self.df.empty:
            return pd.DataFrame(columns=["Subject", "Average", "Max", "Min"])
        out = self.df.groupby("Subject")["Marks"].agg(
            Average="mean", Max="max", Min="min"
        ).round(2).reset_index()
        return out.sort_values("Average", ascending=False).reset_index(drop=True)

    def class_analysis(self) -> pd.DataFrame:
        if self.summary.empty:
            return pd.DataFrame(columns=["Class", "AvgPercentage", "Students"])
        out = self.summary.groupby("Class").agg(
            AvgPercentage=("Percentage", "mean"),
            Students=("StudentID", "nunique"),
        ).round(2).reset_index()
        return out.sort_values("AvgPercentage", ascending=False).reset_index(drop=True)

    def highest_subject(self) -> str:
        sa = self.subject_analysis()
        return "N/A" if sa.empty else sa.iloc[0]["Subject"]

    def lowest_subject(self) -> str:
        sa = self.subject_analysis()
        return "N/A" if sa.empty else sa.iloc[-1]["Subject"]

    def overall_stats(self) -> dict:
        if self.df.empty:
            return {k: 0 for k in ["mean", "median", "max", "min", "std"]}
        marks = self.df["Marks"].to_numpy()
        return {
            "mean": float(np.mean(marks)),
            "median": float(np.median(marks)),
            "max": float(np.max(marks)),
            "min": float(np.min(marks)),
            "std": float(np.std(marks)),
        }

    def grade_distribution(self) -> pd.Series:
        if self.summary.empty:
            return pd.Series(dtype=int)
        order = ["A+", "A", "B", "C", "D", "Fail"]
        counts = self.summary["Grade"].value_counts()
        return counts.reindex(order, fill_value=0)

    def pass_fail_counts(self) -> dict:
        if self.summary.empty:
            return {"Pass": 0, "Fail": 0}
        fail = int((self.summary["Grade"] == "Fail").sum())
        return {"Pass": len(self.summary) - fail, "Fail": fail}
