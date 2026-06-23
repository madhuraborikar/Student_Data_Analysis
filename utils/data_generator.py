import numpy as np
import pandas as pd
import os
import random


SUBJECTS = ["Math", "Science", "English", "History", "Computer Science"]

FIRST_NAMES = [
    "Aarav", "Priya", "Rahul", "Sneha", "Vikram",
    "Anjali", "Rohan", "Kavya", "Arjun", "Pooja",
    "Amit", "Divya", "Karan", "Neha", "Siddharth",
    "Riya", "Manish", "Swati", "Deepak", "Ananya",
]

LAST_NAMES = [
    "Sharma", "Patel", "Singh", "Kumar", "Mehta",
    "Joshi", "Gupta", "Rao", "Nair", "Iyer",
    "Verma", "Mishra", "Reddy", "Shah", "Pillai",
]


def generate_full_name():
    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)
    return first + " " + last


def assign_grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 45:
        return "D"
    else:
        return "F"


def generate_student_data(num_students=200, seed=42):
    np.random.seed(seed)
    random.seed(seed)

    student_ids = ["STU" + str(i).zfill(4) for i in range(1, num_students + 1)]
    names = [generate_full_name() for _ in range(num_students)]
    ages = np.random.randint(15, 19, size=num_students).tolist()
    sections = np.random.choice(["A", "B", "C", "D"], size=num_students).tolist()
    attendance = np.round(attendance, 1).tolist()

    subject_scores = {}
    for subject in SUBJECTS:
        base = np.random.normal(loc=70, scale=15, size=num_students)
        subject_scores[subject] = np.clip(np.round(base, 1), 0, 100).tolist()
    #loc : avg
    #scale : standard deviation
    months = ["January", "February", "March", "April", "May", "June"]
    monthly_scores = {}
    for month in months:
        base = np.random.normal(loc=68, scale=10, size=num_students)
        monthly_scores[month] = np.clip(np.round(base, 1), 0, 100).tolist()

    records = []
    for i in range(num_students):
        row = {}
        row["student_id"] = student_ids[i]
        row["name"] = names[i]
        row["age"] = ages[i]
        row["section"] = sections[i]
        row["attendance_pct"] = attendance[i]

        for subject in SUBJECTS:
            row[subject] = subject_scores[subject][i]

        for month in months:
            row[month] = monthly_scores[month][i]

        subject_vals = [subject_scores[subject][i] for subject in SUBJECTS]
        overall = round(float(np.mean(subject_vals)), 2)
        row["overall_score"] = overall
        row["grade"] = assign_grade(overall)

        records.append(row)

    df = pd.DataFrame(records)
    return df


def save_data(df, filepath):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)
    print("Data saved to: " + filepath)


def load_data(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError("Dataset not found at: " + filepath)
    df = pd.read_csv(filepath)
    print("Data loaded from: " + filepath)
    return df
