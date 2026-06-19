"""Matplotlib chart generation. All charts saved as PNG."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .analytics import Analytics
from .utils import CHARTS_DIR, ensure_dirs


class Visualizer:
    def __init__(self, df):
        ensure_dirs()
        self.analytics = Analytics(df)

    def _save(self, name: str) -> str:
        path = os.path.join(CHARTS_DIR, name)
        plt.tight_layout()
        plt.savefig(path, dpi=120, bbox_inches="tight")
        plt.close()
        return path

    def grade_distribution_pie(self) -> str:
        dist = self.analytics.grade_distribution()
        dist = dist[dist > 0]
        plt.figure(figsize=(7, 7))
        if dist.empty:
            plt.text(0.5, 0.5, "No data", ha="center")
        else:
            plt.pie(dist.values, labels=dist.index, autopct="%1.1f%%", startangle=90)
        plt.title("Grade Distribution")
        return self._save("grade_distribution_pie.png")

    def subject_average_bar(self) -> str:
        sa = self.analytics.subject_analysis()
        plt.figure(figsize=(9, 5))
        plt.bar(sa["Subject"], sa["Average"], color="#3b82f6")
        plt.title("Subject-wise Average Marks")
        plt.ylabel("Average Marks")
        plt.xticks(rotation=20)
        return self._save("subject_average_bar.png")

    def class_performance_bar(self) -> str:
        ca = self.analytics.class_analysis()
        plt.figure(figsize=(9, 5))
        plt.bar(ca["Class"], ca["AvgPercentage"], color="#10b981")
        plt.title("Class Performance Comparison")
        plt.ylabel("Average Percentage")
        return self._save("class_performance_bar.png")

    def top_students_bar(self, n: int = 10) -> str:
        top = self.analytics.top_students(n)
        plt.figure(figsize=(10, 5))
        plt.bar(top["Name"], top["Percentage"], color="#f59e0b")
        plt.title(f"Top {len(top)} Students")
        plt.ylabel("Percentage")
        plt.xticks(rotation=30)
        return self._save("top_students_bar.png")

    def pass_fail_chart(self) -> str:
        pf = self.analytics.pass_fail_counts()
        plt.figure(figsize=(6, 6))
        plt.pie(pf.values(), labels=pf.keys(),
                autopct="%1.1f%%", colors=["#22c55e", "#ef4444"], startangle=90)
        plt.title("Pass vs Fail")
        return self._save("pass_fail_pie.png")

    def generate_all(self) -> list:
        return [
            self.grade_distribution_pie(),
            self.subject_average_bar(),
            self.class_performance_bar(),
            self.top_students_bar(),
            self.pass_fail_chart(),
        ]
