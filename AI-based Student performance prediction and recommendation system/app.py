from flask import Flask, render_template, request
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from predict import predict_student
from database import init_db, save_prediction

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    student = {
        "age":                    int(request.form["age"]),
        "study_hours":            float(request.form["study_hours"]),
        "attendance":             float(request.form["attendance"]),
        "sleep_hours":            float(request.form["sleep_hours"]),
        "previous_grade":         float(request.form["previous_grade"]),
        "assignments_completed":  int(request.form["assignments_completed"]),
        "practice_tests_taken":   int(request.form["practice_tests_taken"]),
        "social_media_hours":     float(request.form["social_media_hours"]),
        "motivation_level":       float(request.form["motivation_level"]),
        "mental_health_score":    float(request.form["mental_health_score"]),
        "notes_quality_score":    float(request.form["notes_quality_score"]),
        "time_management_score":  float(request.form["time_management_score"]),
        "gender":                 request.form["gender"],
        "family_income":          request.form["family_income"],
        "parent_education":       request.form["parent_education"],
        "internet_access":        request.form["internet_access"],
        "device_type":            request.form["device_type"],
        "school_type":            request.form["school_type"],
        "extracurriculars":       request.form["extracurriculars"],
    }
    score, grade, tips = predict_student(student)
    save_prediction(student, score, grade, tips)
    return render_template("result.html", score=round(score, 2), grade=grade, tips=tips, student=student)

if __name__ == "__main__":
    app.run(debug=True)
