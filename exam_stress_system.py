import csv
from datetime import datetime

print("\n🧠 Exam Stress Monitoring & Risk Assessment System")
print("Disclaimer: This tool is for self-assessment only and not a medical diagnosis.\n")

# ---------- USER PROFILE ----------
name = input("Enter your name: ").strip()
exam = input("Enter exam name (Semester / Board / Competitive): ").strip()

# ---------- QUESTIONS (WITH WEIGHTS) ----------
questions = [
    ("Sleep quality before exams", 2),
    ("Ability to focus while studying", 2),
    ("Level of exam-related anxiety", 3),
    ("Confidence in preparation", 2),
    ("Mental exhaustion during exam period", 3)
]

responses = {}
total_score = 0
max_score = 0

print("\nRate each question from 1 (Low) to 5 (High)\n")

for question, weight in questions:
    while True:
        try:
            score = int(input(f"{question}: "))
            if 1 <= score <= 5:
                responses[question] = score
                total_score += score * weight
                max_score += 5 * weight
                break
            else:
                print("Enter a number between 1 and 5.")
        except:
            print("Invalid input. Enter a number.")

# ---------- STRESS CALCULATION ----------
stress_percentage = round((total_score / max_score) * 100, 2)

if stress_percentage <= 35:
    level = "LOW"
elif stress_percentage <= 65:
    level = "MODERATE"
else:
    level = "HIGH"

# ---------- RISK RULE ENGINE ----------
risk_flags = []

if responses["Sleep quality before exams"] >= 4 and responses["Mental exhaustion during exam period"] >= 4:
    risk_flags.append("Burnout Risk")

if responses["Level of exam-related anxiety"] >= 4 and responses["Ability to focus while studying"] >= 4:
    risk_flags.append("High Anxiety Risk")

if responses["Confidence in preparation"] <= 2 and responses["Mental exhaustion during exam period"] >= 4:
    risk_flags.append("Preparation Fatigue Risk")

# ---------- OUTPUT ----------
print("\n📊 ASSESSMENT RESULT")
print("Stress Level:", level)
print("Stress Percentage:", stress_percentage, "%")

if risk_flags:
    print("\n⚠ Identified Risk Indicators:")
    for risk in risk_flags:
        print("-", risk)
else:
    print("\nNo critical risk indicators detected.")

# ---------- SAVE DATA ----------
file_exists = False
try:
    with open("stress_data.csv", "r"):
        file_exists = True
except:
    pass

with open("stress_data.csv", "a", newline="") as file:
    writer = csv.writer(file)
    if not file_exists:
        writer.writerow(["Date", "Name", "Exam", "StressPercentage", "Level", "Risks"])
    writer.writerow([
        datetime.now().strftime("%Y-%m-%d"),
        name,
        exam,
        stress_percentage,
        level,
        "; ".join(risk_flags) if risk_flags else "None"
    ])

# ---------- TREND ANALYSIS ----------
previous_scores = []

with open("stress_data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["Name"] == name and row["Exam"] == exam:
            previous_scores.append(float(row["StressPercentage"]))

print("\n📈 Stress Trend Analysis:")
if len(previous_scores) >= 2:
    if previous_scores[-1] > previous_scores[-2]:
        print("Trend: Increasing ⚠")
    elif previous_scores[-1] < previous_scores[-2]:
        print("Trend: Improving ✅")
    else:
        print("Trend: Stable")
else:
    print("Not enough historical data to determine trend.")

print("\n📁 Assessment saved to stress_data.csv")
