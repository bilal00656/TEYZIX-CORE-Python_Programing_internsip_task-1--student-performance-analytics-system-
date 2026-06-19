# Student Performance Analytics System

A data-driven Python application for managing student academic records,
computing performance metrics, generating reports, and visualizing analytics.
Built with **pandas**, **numpy**, **matplotlib**, **scikit-learn**, and
**streamlit**.

## ✨ Features

- **Data management** — load/validate students from CSV, auto-seed sample data.
- **Student CRUD** — view, add, update, delete, search, persist to CSV.
- **Performance calculations** — totals, averages, percentages, A+/A/B/C/D/Fail grading.
- **Analytics** — top students, weak students, per-subject & per-class breakdowns, overall statistics (mean, median, std, min, max).
- **Reports** — `summary_report.txt` + per-class CSVs in `reports/class_reports/`.
- **Visualizations** — grade pie, subject bar, class comparison, top students, pass/fail (saved to `visualizations/charts/`).
- **Bonus: ML Prediction** — Linear Regression model predicts a student's expected percentage.
- **Bonus: Streamlit Dashboard** — upload CSV, browse data, see charts, download reports.
- **Bonus: Email Reports** — SMTP delivery of the generated summary report.

## 🧰 Requirements

- Python 3.12+
- See `requirements.txt`

## 📦 Installation

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Terminal application:

```bash
python main.py
```

Streamlit dashboard:

```bash
streamlit run dashboard.py
```

## 📁 Project Structure

```
StudentPerformanceAnalytics/
├── main.py
├── dashboard.py
├── requirements.txt
├── README.md
├── data/
│   └── students.csv          # auto-generated on first run
├── reports/
│   ├── summary_report.txt
│   └── class_reports/
├── visualizations/
│   └── charts/
├── modules/
│   ├── data_manager.py
│   ├── student_manager.py
│   ├── analytics.py
│   ├── reporting.py
│   ├── visualization.py
│   ├── grade_calculator.py
│   ├── predictor.py
│   ├── emailer.py
│   └── utils.py
└── screenshots/
```

## 🧪 Dataset Format

`data/students.csv` columns:

```
StudentID,Name,Class,Subject,Marks
1001,Ali,BSCS-1,Programming,88
```

If the file is missing or empty, the system seeds 60+ realistic records automatically.

## 🎓 Grading Scale

| Percentage | Grade |
|------------|-------|
| 90–100     | A+    |
| 80–89      | A     |
| 70–79      | B     |
| 60–69      | C     |
| 50–59      | D     |
| < 50       | Fail  |

## 📧 Email Configuration (Bonus)

Configure environment variables before using `modules/emailer.py`:

```bash
export SMTP_HOST=smtp.gmail.com
export SMTP_PORT=465
export SMTP_USER=you@example.com
export SMTP_PASS=your_app_password
export SMTP_FROM=you@example.com
```

## 📸 Screenshots

Place terminal/dashboard screenshots in the `screenshots/` folder.

## 🚀 Future Improvements

- Authentication & per-teacher dashboards
- Persist to a SQL database (SQLite/PostgreSQL)
- More ML models (classification of at-risk students)
- PDF report export
- REST API layer

## 👤 Author

Built an internship-level project by Bilal Hassan.
