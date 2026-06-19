"""CRUD operations on student records (in-memory DataFrame + CSV persistence)."""
import pandas as pd
from .data_manager import DataManager


class StudentManager:
    def __init__(self, data_manager: DataManager):
        self.dm = data_manager
        self.df: pd.DataFrame = self.dm.load()
        self._dirty = False

    # ------- Read -------
    def all(self) -> pd.DataFrame:
        return self.df.copy()

    def search(self, query: str) -> pd.DataFrame:
        q = str(query).strip().lower()
        if not q:
            return self.df.iloc[0:0]
        mask = (
            self.df["Name"].str.lower().str.contains(q, na=False)
            | self.df["StudentID"].astype(str).str.contains(q)
            | self.df["Class"].str.lower().str.contains(q, na=False)
        )
        return self.df[mask].copy()

    # ------- Create -------
    def add(self, student_id, name, cls, subject, marks) -> None:
        row = self.dm.normalize_new_row(student_id, name, cls, subject, marks)
        exists = ((self.df["StudentID"] == row["StudentID"])
                  & (self.df["Subject"] == row["Subject"])).any()
        if exists:
            raise ValueError(
                f"Student {row['StudentID']} already has marks for {row['Subject']}."
            )
        self.df = pd.concat([self.df, pd.DataFrame([row])], ignore_index=True)
        self._dirty = True

    # ------- Update -------
    def update(self, student_id: int, subject: str, new_marks: float) -> bool:
        sid = int(student_id)
        mask = (self.df["StudentID"] == sid) & (
            self.df["Subject"].str.lower() == str(subject).strip().lower()
        )
        if not mask.any():
            return False
        from .utils import validate_marks
        self.df.loc[mask, "Marks"] = validate_marks(new_marks)
        self._dirty = True
        return True

    # ------- Delete -------
    def delete(self, student_id: int) -> int:
        sid = int(student_id)
        before = len(self.df)
        self.df = self.df[self.df["StudentID"] != sid].reset_index(drop=True)
        removed = before - len(self.df)
        if removed:
            self._dirty = True
        return removed

    # ------- Persist -------
    def save(self) -> None:
        self.dm.save(self.df)
        self._dirty = False

    @property
    def dirty(self) -> bool:
        return self._dirty
