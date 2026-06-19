"""Load, validate, persist and seed the CSV dataset."""
import os
import random
import pandas as pd
from .utils import CSV_PATH, REQUIRED_COLUMNS, ensure_dirs, validate_marks


class DataManager:
    """Encapsulates CSV I/O and validation."""

    def __init__(self, csv_path: str = CSV_PATH):
        self.csv_path = csv_path
        ensure_dirs()
        if not os.path.exists(self.csv_path):
            self.seed_sample_data()

    # ---------------- IO ----------------
    def load(self) -> pd.DataFrame:
        try:
            df = pd.read_csv(self.csv_path)
        except FileNotFoundError:
            print(f"[!] CSV not found at {self.csv_path}. Re-seeding sample data.")
            self.seed_sample_data()
            df = pd.read_csv(self.csv_path)
        except pd.errors.EmptyDataError:
            print("[!] CSV is empty. Re-seeding sample data.")
            self.seed_sample_data()
            df = pd.read_csv(self.csv_path)
        except pd.errors.ParserError as e:
            raise RuntimeError(f"CSV is corrupted: {e}")

        return self.validate(df)

    def save(self, df: pd.DataFrame) -> None:
        df.to_csv(self.csv_path, index=False)

    # ---------------- Validation ----------------
    @staticmethod
    def validate(df: pd.DataFrame) -> pd.DataFrame:
        missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")

        df = df.copy()
        before = len(df)
        df = df.dropna(subset=REQUIRED_COLUMNS)
        if len(df) < before:
            print(f"[!] Dropped {before - len(df)} rows with missing values.")

        df["Name"] = df["Name"].astype(str).str.strip()
        df = df[df["Name"] != ""]

        try:
            df["StudentID"] = df["StudentID"].astype(int)
            df["Marks"] = df["Marks"].astype(float)
        except ValueError as e:
            raise ValueError(f"Invalid numeric data in CSV: {e}")

        df = df[(df["Marks"] >= 0) & (df["Marks"] <= 100)]

        # Duplicate (StudentID, Subject) pairs aren't allowed
        dupes = df.duplicated(subset=["StudentID", "Subject"])
        if dupes.any():
            print(f"[!] Removing {dupes.sum()} duplicate (StudentID,Subject) row(s).")
            df = df[~dupes]

        return df.reset_index(drop=True)

    # ---------------- Seeding ----------------
    def seed_sample_data(self) -> None:
        ensure_dirs()
        names = ["Ali", "Sara", "Ahmed", "Ayesha", "Bilal", "Fatima", "Hamza",
                 "Zainab", "Usman", "Hira", "Faisal", "Maryam", "Imran", "Noor",
                 "Tariq", "Saima", "Kashif", "Rabia", "Adeel", "Mehwish"]
        classes = ["BSCS-1", "BSCS-2", "BSCS-3"]
        subjects = ["Programming", "Database", "Mathematics", "Networks", "AI"]

        random.seed(7)
        rows = []
        sid = 1001
        for name in names:
            cls = random.choice(classes)
            for sub in random.sample(subjects, k=3):
                rows.append({
                    "StudentID": sid,
                    "Name": name,
                    "Class": cls,
                    "Subject": sub,
                    "Marks": random.randint(35, 99),
                })
            sid += 1

        pd.DataFrame(rows).to_csv(self.csv_path, index=False)
        print(f"[i] Seeded sample dataset at {self.csv_path} ({len(rows)} rows).")

    # ---------------- Helper ----------------
    @staticmethod
    def normalize_new_row(student_id, name, cls, subject, marks) -> dict:
        name = str(name).strip()
        if not name:
            raise ValueError("Name cannot be empty.")
        return {
            "StudentID": int(student_id),
            "Name": name,
            "Class": str(cls).strip(),
            "Subject": str(subject).strip(),
            "Marks": validate_marks(marks),
        }
