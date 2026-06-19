"""Grade & performance calculations."""
import pandas as pd
from .utils import assign_grade


class GradeCalculator:
    """Compute totals, averages, percentages and grades per student."""

    MAX_MARKS_PER_SUBJECT = 100

    @classmethod
    def per_student_summary(cls, df: pd.DataFrame) -> pd.DataFrame:
        if df.empty:
            return pd.DataFrame(
                columns=["StudentID", "Name", "Class", "Subjects",
                         "Total", "Average", "Percentage", "Grade"]
            )

        grouped = df.groupby(["StudentID", "Name", "Class"]).agg(
            Subjects=("Subject", "count"),
            Total=("Marks", "sum"),
            Average=("Marks", "mean"),
        ).reset_index()

        grouped["Percentage"] = (
            grouped["Total"] / (grouped["Subjects"] * cls.MAX_MARKS_PER_SUBJECT) * 100
        ).round(2)
        grouped["Average"] = grouped["Average"].round(2)
        grouped["Grade"] = grouped["Percentage"].apply(assign_grade)
        return grouped.sort_values("Percentage", ascending=False).reset_index(drop=True)
