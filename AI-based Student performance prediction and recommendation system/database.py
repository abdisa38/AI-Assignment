import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "predictions.db")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id                  INTEGER PRIMARY KEY AUTOINCREMENT,
                age                 INTEGER,
                study_hours         REAL,
                attendance          REAL,
                sleep_hours         REAL,
                previous_grade      REAL,
                assignments_completed INTEGER,
                practice_tests_taken  INTEGER,
                social_media_hours  REAL,
                motivation_level    REAL,
                mental_health_score REAL,
                notes_quality_score REAL,
                time_management_score REAL,
                gender              TEXT,
                family_income       TEXT,
                parent_education    TEXT,
                internet_access     TEXT,
                device_type         TEXT,
                school_type         TEXT,
                extracurriculars    TEXT,
                predicted_score     REAL,
                grade_category      TEXT,
                recommendations     TEXT,
                created_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_prediction(student: dict, score: float, grade: str, tips: list):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO predictions (
                age, study_hours, attendance, sleep_hours, previous_grade,
                assignments_completed, practice_tests_taken, social_media_hours,
                motivation_level, mental_health_score, notes_quality_score, time_management_score,
                gender, family_income, parent_education, internet_access,
                device_type, school_type, extracurriculars,
                predicted_score, grade_category, recommendations
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            student["age"], student["study_hours"], student["attendance"],
            student["sleep_hours"], student["previous_grade"],
            student["assignments_completed"], student["practice_tests_taken"],
            student["social_media_hours"], student["motivation_level"],
            student["mental_health_score"], student["notes_quality_score"],
            student["time_management_score"], student["gender"],
            student["family_income"], student["parent_education"],
            student["internet_access"], student["device_type"],
            student["school_type"], student["extracurriculars"],
            score, grade, " | ".join(tips)
        ))
