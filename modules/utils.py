"""Utility helpers: paths, banners, validation, formatted printing."""
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
CLASS_REPORTS_DIR = os.path.join(REPORTS_DIR, "class_reports")
CHARTS_DIR = os.path.join(BASE_DIR, "visualizations", "charts")
CSV_PATH = os.path.join(DATA_DIR, "students.csv")

REQUIRED_COLUMNS = ["StudentID", "Name", "Class", "Subject", "Marks"]


def ensure_dirs():
    for d in (DATA_DIR, REPORTS_DIR, CLASS_REPORTS_DIR, CHARTS_DIR):
        os.makedirs(d, exist_ok=True)


def banner(title: str) -> str:
    line = "=" * 60
    return f"\n{line}\n{title.center(60)}\n{line}"


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def pause():
    try:
        input("\nPress Enter to continue...")
    except EOFError:
        pass


def safe_int(value, field="value"):
    try:
        return int(value)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid integer for {field}: {value!r}")


def safe_float(value, field="value"):
    try:
        return float(value)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid number for {field}: {value!r}")


def validate_marks(marks) -> float:
    m = safe_float(marks, "Marks")
    if m < 0 or m > 100:
        raise ValueError("Marks must be between 0 and 100.")
    return m


def assign_grade(percentage: float) -> str:
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "Fail"
