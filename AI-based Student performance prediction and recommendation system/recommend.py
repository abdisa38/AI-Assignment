def get_grade_category(score):
    if score >= 90: return "A"
    if score >= 75: return "B"
    if score >= 60: return "C"
    if score >= 45: return "D"
    return "F"

def recommend(predicted_score, student):
    grade = get_grade_category(predicted_score)
    tips  = []

    if grade in ("D", "F"):
        if student.get("study_hours", 10) < 3:
            tips.append("📚 Increase daily study hours to at least 3 hours.")
        if student.get("attendance", 100) < 75:
            tips.append("🏫 Improve attendance — aim for at least 75%.")
        if student.get("sleep_hours", 8) < 6:
            tips.append("😴 Get more sleep — at least 6–8 hours per night.")
        if student.get("assignments_completed", 10) < 6:
            tips.append("📝 Complete more assignments consistently.")
        if student.get("practice_tests_taken", 5) < 3:
            tips.append("📋 Take more practice tests to prepare for exams.")
        if student.get("social_media_hours", 0) > 3:
            tips.append("📵 Reduce social media usage — currently too high.")
        if not tips:
            tips.append("⚠️  Review all subjects and seek teacher support.")

    elif grade == "C":
        if student.get("study_hours", 10) < 4:
            tips.append("📚 Try to study at least 4 hours daily to reach a B.")
        if student.get("practice_tests_taken", 5) < 4:
            tips.append("📋 More practice tests will help solidify your understanding.")
        if student.get("assignments_completed", 10) < 8:
            tips.append("📝 Aim to complete all assignments.")

    elif grade == "B":
        if student.get("study_hours", 10) < 5:
            tips.append("📚 A bit more study time could push you to an A.")
        if student.get("practice_tests_taken", 5) < 5:
            tips.append("📋 Keep practicing — you're close to an A.")

    else:
        tips.append("🌟 Excellent performance! Keep up the great work.")

    return grade, tips
