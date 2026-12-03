import json
import os
from datetime import datetime

DATA_FILE = "data.json"

GRADE_POINTS = {
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "C-": 1.7,
    "D+": 1.3,
    "D": 1.0,
    "F": 0.0,
}


def load_data(filepath=DATA_FILE):
    if not os.path.exists(filepath):
        return {"courses": [], "sessions": []}
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data, filepath=DATA_FILE):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def calculate_gpa(courses):
    total_points = 0.0
    total_credits = 0
    for course in courses:
        grade = course["grade"].upper()
        credits = course["credits"]
        if grade in GRADE_POINTS:
            total_points += GRADE_POINTS[grade] * credits
            total_credits += credits
    if total_credits == 0:
        return 0.0
    return round(total_points / total_credits, 2)


def add_course(data, name, credits, grade):
    grade = grade.upper()
    if grade not in GRADE_POINTS:
        raise ValueError(f"Invalid grade '{grade}'. Valid grades: {', '.join(GRADE_POINTS.keys())}")
    if credits <= 0:
        raise ValueError("Credit hours must be positive.")
    data["courses"].append({"name": name, "credits": credits, "grade": grade})


def log_study_session(data, subject, minutes):
    if minutes <= 0:
        raise ValueError("Study minutes must be positive.")
    data["sessions"].append({
        "subject": subject,
        "minutes": minutes,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    })


def total_study_hours(data):
    total_mins = sum(s["minutes"] for s in data["sessions"])
    return round(total_mins / 60, 2)


def main():
    data = load_data()
    print("=== FocusFlow: Student Study & GPA Tracker ===")
    print("Built by Ali Muhammad | SZABIST, Islamabad\n")

    while True:
        print("1. Add Course")
        print("2. View Courses & GPA")
        print("3. Log Study Session")
        print("4. View Study Summary")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            name = input("Course name: ").strip()
            try:
                credits = int(input("Credit hours: ").strip())
                grade = input("Grade (e.g., A, B+, C): ").strip()
                add_course(data, name, credits, grade)
                save_data(data)
                print(f"Added '{name}' successfully!\n")
            except ValueError as e:
                print(f"Error: {e}\n")

        elif choice == "2":
            if not data["courses"]:
                print("No courses added yet.\n")
            else:
                print("\n--- Courses ---")
                for c in data["courses"]:
                    print(f"- {c['name']} ({c['credits']} cr): {c['grade']}")
                print(f"Current GPA: {calculate_gpa(data['courses'])}\n")

        elif choice == "3":
            subject = input("Subject studied: ").strip()
            try:
                minutes = int(input("Duration (minutes): ").strip())
                log_study_session(data, subject, minutes)
                save_data(data)
                print(f"Logged {minutes} mins for '{subject}'.\n")
            except ValueError as e:
                print(f"Error: {e}\n")

        elif choice == "4":
            print(f"\nTotal study sessions: {len(data['sessions'])}")
            print(f"Total study time: {total_study_hours(data)} hours\n")

        elif choice == "5":
            print("Goodbye! Keep up the great work.")
            break
        else:
            print("Invalid choice. Please select 1-5.\n")


if __name__ == "__main__":
    main()
