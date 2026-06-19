"""
Student Performance Analytics System
====================================
Terminal entry point. Run with:
    python main.py
"""
from tabulate import tabulate

from modules.data_manager import DataManager
from modules.student_manager import StudentManager
from modules.analytics import Analytics
from modules.reporting import Reporter
from modules.visualization import Visualizer
from modules.predictor import PerformancePredictor
from modules.utils import banner, pause


def print_df(df, title=None):
    if title:
        print(f"\n-- {title} --")
    if df is None or len(df) == 0:
        print("(no records)")
        return
    print(tabulate(df, headers="keys", tablefmt="github", showindex=False))


def menu() -> str:
    print(banner("STUDENT PERFORMANCE ANALYTICS SYSTEM"))
    options = [
        "1.  View All Students",
        "2.  Add Student",
        "3.  Update Student Marks",
        "4.  Delete Student",
        "5.  Search Student",
        "6.  Save Changes",
        "7.  Analytics",
        "8.  Generate Reports",
        "9.  Generate Visualizations",
        "10. Predict Performance (ML)",
        "0.  Exit",
    ]
    print("\n".join(options))
    return input("\nChoose an option: ").strip()


def handle_add(sm: StudentManager):
    try:
        sid = input("Student ID: ")
        name = input("Name: ")
        cls = input("Class (e.g. BSCS-1): ")
        subject = input("Subject: ")
        marks = input("Marks (0-100): ")
        sm.add(sid, name, cls, subject, marks)
        print("[OK] Student record added (remember to Save).")
    except ValueError as e:
        print(f"[!] {e}")


def handle_update(sm: StudentManager):
    try:
        sid = int(input("Student ID: "))
        subject = input("Subject: ")
        marks = input("New marks: ")
        if sm.update(sid, subject, marks):
            print("[OK] Updated.")
        else:
            print("[!] No matching record found.")
    except ValueError as e:
        print(f"[!] {e}")


def handle_delete(sm: StudentManager):
    try:
        sid = int(input("Student ID to delete: "))
        removed = sm.delete(sid)
        print(f"[OK] Removed {removed} record(s)." if removed else "[!] Not found.")
    except ValueError as e:
        print(f"[!] {e}")


def handle_search(sm: StudentManager):
    q = input("Search (name / id / class): ")
    print_df(sm.search(q), title=f"Search results for '{q}'")


def handle_analytics(sm: StudentManager):
    a = Analytics(sm.all())
    print_df(a.top_students(10), "Top 10 Students")
    print_df(a.weak_students(), "Weak Students (<50%)")
    print_df(a.subject_analysis(), "Subject Analysis")
    print_df(a.class_analysis(), "Class Analysis")
    print(f"\nHighest scoring subject: {a.highest_subject()}")
    print(f"Lowest scoring subject:  {a.lowest_subject()}")
    print("\nOverall Stats:")
    for k, v in a.overall_stats().items():
        print(f"  {k.capitalize():<8}: {v:.2f}")
    print("\nGrade Distribution:")
    print(a.grade_distribution().to_string())


def handle_reports(sm: StudentManager):
    r = Reporter(sm.all())
    summary_path = r.generate_summary_report()
    class_paths = r.generate_class_reports()
    print(f"[OK] Summary report: {summary_path}")
    for p in class_paths:
        print(f"[OK] Class report:   {p}")


def handle_visualizations(sm: StudentManager):
    v = Visualizer(sm.all())
    for p in v.generate_all():
        print(f"[OK] Chart saved: {p}")


def handle_predict(sm: StudentManager):
    try:
        p = PerformancePredictor(sm.all())
        subjects = int(input("Number of subjects: "))
        avg = float(input("Average marks (0-100): "))
        pct = p.predict(subjects, avg)
        print(f"\nPredicted percentage: {pct:.2f}%")
    except ValueError as e:
        print(f"[!] {e}")


def main():
    print(banner("Loading Student Performance Analytics System"))
    try:
        dm = DataManager()
        sm = StudentManager(dm)
    except Exception as e:
        print(f"[FATAL] Could not initialize data: {e}")
        return

    actions = {
        "1": lambda: print_df(sm.all(), "All Students"),
        "2": lambda: handle_add(sm),
        "3": lambda: handle_update(sm),
        "4": lambda: handle_delete(sm),
        "5": lambda: handle_search(sm),
        "6": lambda: (sm.save(), print("[OK] Changes saved to CSV.")),
        "7": lambda: handle_analytics(sm),
        "8": lambda: handle_reports(sm),
        "9": lambda: handle_visualizations(sm),
        "10": lambda: handle_predict(sm),
    }

    while True:
        try:
            choice = menu()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if choice == "0":
            if sm.dirty:
                ans = input("Unsaved changes. Save now? (y/n): ").strip().lower()
                if ans == "y":
                    sm.save()
                    print("[OK] Saved.")
            print("Goodbye!")
            break

        action = actions.get(choice)
        if not action:
            print("[!] Invalid choice.")
            continue
        try:
            action()
        except Exception as e:
            print(f"[!] Error: {e}")
        pause()


if __name__ == "__main__":
    main()
