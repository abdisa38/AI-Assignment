import os
import pickle
import numpy as np
import pandas as pd
from recommend import recommend

DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(DIR, "model.pkl"), "rb") as f:
    model = pickle.load(f)
with open(os.path.join(DIR, "scaler.pkl"), "rb") as f:
    scaler = pickle.load(f)
with open(os.path.join(DIR, "feature_cols.pkl"), "rb") as f:
    FEATURE_COLS = pickle.load(f)

ENCODINGS = {
    "gender":           {"Female": 0, "Male": 1},
    "family_income":    {"High": 0, "Low": 1, "Medium": 2},
    "parent_education": {"Bachelor": 0, "High School": 1, "Master": 2, "PhD": 3},
    "internet_access":  {"No": 0, "Yes": 1},
    "device_type":      {"Laptop": 0, "Mobile": 1, "Tablet": 2},
    "school_type":      {"Private": 0, "Public": 1},
    "extracurriculars": {"Coding Club": 0, "Debate": 1, "Music": 2, "None": 3, "Sports": 4},
}

def predict_student(student: dict):
    row = {col: ENCODINGS[col][student[col]] if col in ENCODINGS else student[col] for col in FEATURE_COLS}
    X = pd.DataFrame([row], columns=FEATURE_COLS)
    X_scaled = pd.DataFrame(scaler.transform(X), columns=FEATURE_COLS)
    score = float(np.clip(model.predict(X_scaled)[0], 0, 100))
    grade, tips = recommend(score, student)
    return score, grade, tips


if __name__ == "__main__":
    print("Enter student details:")
    student = {
        "age":                   int(input("Age: ")),
        "study_hours":           float(input("Study hours/day: ")),
        "attendance":            float(input("Attendance (%): ")),
        "sleep_hours":           float(input("Sleep hours/day: ")),
        "previous_grade":        float(input("Previous grade (0-100): ")),
        "assignments_completed": int(input("Assignments completed: ")),
        "practice_tests_taken":  int(input("Practice tests taken: ")),
        "social_media_hours":    float(input("Social media hours/day: ")),
        "motivation_level":      float(input("Motivation level (1-10): ")),
        "mental_health_score":   float(input("Mental health score (1-10): ")),
        "notes_quality_score":   float(input("Notes quality score (1-10): ")),
        "time_management_score": float(input("Time management score (1-10): ")),
        "gender":                input("Gender (Female/Male): "),
        "family_income":         input("Family income (Low/Medium/High): "),
        "parent_education":      input("Parent education (High School/Bachelor/Master/PhD): "),
        "internet_access":       input("Internet access (Yes/No): "),
        "device_type":           input("Device type (Laptop/Mobile/Tablet): "),
        "school_type":           input("School type (Public/Private): "),
        "extracurriculars":      input("Extracurriculars (None/Coding Club/Debate/Music/Sports): "),
    }

    score, grade, tips = predict_student(student)
    print(f"\nScore: {score:.2f} | Grade: {grade}")
    for tip in tips:
        print(f"  {tip}")
