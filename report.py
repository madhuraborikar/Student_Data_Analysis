import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.data_generator import generate_student_data, save_data, load_data
from utils.statistics import compute_statistics


DATA_PATH = os.path.join("data", "students.csv")
REPORT_PATH = os.path.join("outputs", "summary_report.txt")


def build_report_lines(df, stats):
    lines = []
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines.append("=" * 60)
    lines.append("       STUDENT PERFORMANCE SUMMARY REPORT")
    lines.append("       Generated: " + generated_at)
    lines.append("=" * 60)
    lines.append("")

    lines.append("DATASET OVERVIEW")
    lines.append("-" * 40)
    lines.append("Total Students   : " + str(len(df)))
    lines.append("Sections Present : " + str(sorted(df["section"].unique().tolist())))
    lines.append("Age Range        : " + str(int(df["age"].min())) + " - " + str(int(df["age"].max())) + " years")
    lines.append("")

    lines.append("OVERALL SCORE STATISTICS")
    lines.append("-" * 40)
    for key, val in stats["overall_stats"].items():
        lines.append("  {:12s}: {}".format(key.capitalize(), val))
    lines.append("")

    lines.append("PERCENTILE BREAKDOWN")
    lines.append("-" * 40)
    for key, val in stats["percentiles"].items():
        lines.append("  {:5s}: {}".format(key.upper(), val))
    lines.append("")

    lines.append("GRADE DISTRIBUTION")
    lines.append("-" * 40)
    for grade, data in stats["grade_distribution"].items():
        lines.append("  Grade {:s}: {:>4} students ({:>5.1f}%)".format(
            grade, data["count"], data["percentage"]))
    lines.append("")

    lines.append("SUBJECT AVERAGES")
    lines.append("-" * 40)
    for subject, avg in stats["subject_averages"].items():
        lines.append("  {:22s}: {}".format(subject, avg))
    lines.append("")

    lines.append("SECTION PERFORMANCE")
    lines.append("-" * 40)
    for section, info in stats["section_performance"].items():
        lines.append("  Section " + section + ":")
        lines.append("    Students    : " + str(info["count"]))
        lines.append("    Avg Score   : " + str(info["avg_overall"]))
        lines.append("    Avg Attend  : " + str(info["avg_attendance"]) + "%")
        lines.append("    Top Scorer  : " + info["top_scorer"])
    lines.append("")

    lines.append("MONTHLY SCORE TREND")
    lines.append("-" * 40)
    for month, avg in stats["monthly_averages"].items():
        lines.append("  {:12s}: {}".format(month, avg))
    lines.append("")

    lines.append("ATTENDANCE - SCORE CORRELATION")
    lines.append("-" * 40)
    corr = stats["attendance_score_corr"]
    lines.append("  Pearson r: " + str(corr))
    if abs(corr) >= 0.7:
        strength = "Strong"
    elif abs(corr) >= 0.4:
        strength = "Moderate"
    else:
        strength = "Weak"
    direction = "Positive" if corr >= 0 else "Negative"
    lines.append("  Strength : " + direction + " " + strength + " Correlation")
    lines.append("")

    lines.append("TOP 5 PERFORMING STUDENTS")
    lines.append("-" * 40)
    top = stats["top_students"]
    for _, row in top.iterrows():
        lines.append("  {:10s} | {:25s} | Score: {:>6.2f} | Grade: {}".format(
            row["student_id"], row["name"], row["overall_score"], row["grade"]))
    lines.append("")

    lines.append("STUDENTS NEEDING ATTENTION (Bottom 5)")
    lines.append("-" * 40)
    bottom = stats["bottom_students"]
    for _, row in bottom.iterrows():
        lines.append("  {:10s} | {:25s} | Score: {:>6.2f} | Grade: {}".format(
            row["student_id"], row["name"], row["overall_score"], row["grade"]))
    lines.append("")

    lines.append("=" * 60)
    lines.append("END OF REPORT")
    lines.append("=" * 60)

    return lines


def save_report(lines, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        for line in lines:
            f.write(line + "\n")
    print("Report saved to: " + path)


def generate_report():
    if os.path.exists(DATA_PATH):
        df = load_data(DATA_PATH)
    else:
        print("Dataset not found. Generating new data...")
        df = generate_student_data(num_students=200)
        save_data(df, DATA_PATH)

    stats = compute_statistics(df)
    lines = build_report_lines(df, stats)

    for line in lines:
        print(line)

    save_report(lines, REPORT_PATH)


if __name__ == "__main__":
    generate_report()
