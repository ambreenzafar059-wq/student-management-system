from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "students.csv"
SUBJECTS = ["Mathematics", "English", "Physics", "Computer"]
COLUMNS = ["student_id", "name", "roll_number", "class"] + SUBJECTS

def load_students():
    if DATA_FILE.exists():
        df = pd.read_csv(DATA_FILE, dtype={"roll_number": str, "class": str})
        for col in COLUMNS:
            if col not in df.columns:
                df[col] = ""
        return df[COLUMNS]
    return pd.DataFrame(columns=COLUMNS)

def save_students(df):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_FILE, index=False)

def add_percentage(df):
    df = df.copy()
    if not df.empty:
        df["total_marks"] = df[SUBJECTS].sum(axis=1)
        df["percentage"] = df[SUBJECTS].mean(axis=1)
    return df