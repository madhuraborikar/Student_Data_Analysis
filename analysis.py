import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.data_generator import generate_student_data, save_data, load_data
from utils.statistics import compute_statistics
from utils.visualizer import plot_all_charts


DATA_PATH = os.path.join("data", "students.csv")


def print_separator(title=""):
    line = "-" * 55
    if title:
        print("\n" + line)
        print("  " + title)
        print(line)
    else:
        print(line)


def print_summary(stats):
    print_separator("OVERALL SCORE STATISTICS")
    for key, value in stats["overall_stats"].items():
        print("  {:12s}: {}".format(key.capitalize(), value))

    print_separator("PERCENTILE BREAKDOWN")
    for key, value in stats["percentiles"].items():
        print("  {:5s}: {}".format(key.upper(), value))

    print_separator("GRADE DISTRIBUTION")
    for grade, data in stats["grade_distribution"].items():
        bar = "#" * int(data["percentage"] / 2)
        print("  Grade {:s}: {:>4} students ({:>5.1f}%)  {}".format(
            grade, data["count"], data["percentage"], bar))

    print_separator("SUBJECT AVERAGES")
    for subject, avg in stats["subject_averages"].items():
        print("  {:20s}: {}".format(subject, avg))

    print_separator("SECTION PERFORMANCE")
    for section, info in stats["section_performance"].items():
        print("  Section {:s} | Students: {:>3d} | Avg Score: {:>6.2f} | Avg Attendance: {:>5.1f}%".format(
            section, info["count"], info["avg_overall"], info["avg_attendance"]))
        print("    Top Scorer: " + info["top_scorer"])

    print_separator("MONTHLY SCORE TREND")
    for month, avg in stats["monthly_averages"].items():
        bar = "#" * int(avg / 5)
        print("  {:12s}: {:>5.2f}  {}".format(month, avg, bar))

    print_separator("ATTENDANCE vs SCORE CORRELATION")
    corr = stats["attendance_score_corr"]
    if abs(corr) >= 0.7:
        strength = "Strong"
    elif abs(corr) >= 0.4:
        strength = "Moderate"
    else:
        strength = "Weak"
    direction = "Positive" if corr >= 0 else "Negative"
    print("  Pearson r : " + str(corr))
    print("  Strength  : " + direction + " " + strength + " Correlation")

    print_separator("TOP 5 STUDENTS")
    print(stats["top_students"].to_string(index=False))

    print_separator("BOTTOM 5 STUDENTS (Need Attention)")
    print(stats["bottom_students"].to_string(index=False))


def clean_data(df):
    initial_rows = len(df)
    df = df.drop_duplicates(subset=["student_id"])
    df = df.dropna(subset=["overall_score", "grade"])
    df["overall_score"] = df["overall_score"].clip(0, 100)
    df["attendance_pct"] = df["attendance_pct"].clip(0, 100)
    final_rows = len(df)
    if initial_rows != final_rows:
        print("Removed " + str(initial_rows - final_rows) + " invalid rows during cleaning.")
    return df


def run_pipeline():
    print("=" * 55)
    print("   STUDENT PERFORMANCE ANALYSIS PIPELINE")
    print("=" * 55)

    if os.path.exists(DATA_PATH):
        print("\nExisting dataset found. Loading...")
        df = load_data(DATA_PATH)
    else:
        print("\nGenerating new student dataset (200 students)...")
        df = generate_student_data(num_students=200)
        save_data(df, DATA_PATH)

    print("Total students: " + str(len(df)))
    print("Columns       : " + str(list(df.columns)))

    df = clean_data(df)

    stats = compute_statistics(df)
    print_summary(stats)

    plot_all_charts(df)

    print("\n" + "=" * 55)
    print("  Pipeline complete.")
    print("  Charts saved in: outputs/")
    print("=" * 55)


if __name__ == "__main__":
    run_pipeline()
