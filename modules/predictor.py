"""Bonus: predict expected percentage using Linear Regression."""
import numpy as np
import pandas as pd

try:
    from sklearn.linear_model import LinearRegression
    SKLEARN_OK = True
except Exception:  # pragma: no cover
    SKLEARN_OK = False

from .grade_calculator import GradeCalculator


class PerformancePredictor:
    """Train a tiny LinearRegression: subjects_taken + avg_marks -> percentage."""

    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.model = None
        self._train()

    def _train(self) -> None:
        if not SKLEARN_OK:
            return
        summary = GradeCalculator.per_student_summary(self.df)
        if len(summary) < 3:
            return
        X = summary[["Subjects", "Average"]].to_numpy()
        y = summary["Percentage"].to_numpy()
        self.model = LinearRegression().fit(X, y)

    def predict(self, subjects: int, average_marks: float) -> float:
        if self.model is None:
            # Fallback: percentage ≈ average (since each subject is /100)
            return float(np.clip(average_marks, 0, 100))
        pred = self.model.predict(np.array([[subjects, average_marks]]))[0]
        return float(np.clip(pred, 0, 100))
