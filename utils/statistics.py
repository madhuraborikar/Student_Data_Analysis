import numpy as np
import pandas as pd


SUBJECTS = ["Math", "Science", "English", "History", "Computer Science"]
MONTHS = ["January", "February", "March", "April", "May", "June"]


def compute_basic_stats(series):
    stats = {}
    stats["mean"] = round(float(np.mean(series)), 2)
    stats["median"] = round(float(np.median(series)), 2)
    stats["std"] = round(float(np.std(series)), 2)
    stats["min"] = round(float(np.min(series)), 2)
    stats["max"] = round(float(np.max(series)), 2)
    stats["range"] = round(stats["max"] - stats["min"], 2)
    stats["variance"] = round(float(np.var(series)), 2)
    return stats


def compute_percentiles(series):
    percentiles = {}
    for p in [25, 50, 75, 90, 95]:
        percentiles["p" + str(p)] = round(float(np.percentile(series, p)), 2)
    return percentiles


def grade_distribution(df):
    counts = df["grade"].value_counts().to_dict()
    total = len(df)
    distribution = {}
    for grade in ["A", "B", "C", "D", "F"]:
        count = counts.get(grade, 0)
        distribution[grade] = {
            "count": count,
            "percentage": round((count / total) * 100, 2)
        }
    return distribution


def subject_averages(df):
    averages = {}
    for subject in SUBJECTS:
        averages[subject] = round(float(df[subject].mean()), 2)
    return averages


def section_performance(df):
    result = {}
    for section in sorted(df["section"].unique()):
        subset = df[df["section"] == section]
        result[section] = {
            "count": len(subset),
            "avg_overall": round(float(subset["overall_score"].mean()), 2),
            "avg_attendance": round(float(subset["attendance_pct"].mean()), 2),
            "top_scorer": subset.loc[subset["overall_score"].idxmax(), "name"]
        }
    return result


def monthly_averages(df):
    averages = {}
    for month in MONTHS:
        if month in df.columns:
            averages[month] = round(float(df[month].mean()), 2)
    return averages


def correlation_matrix(df):
    cols = SUBJECTS
    corr = df[cols].corr()
    return corr


def attendance_score_correlation(df):
    corr = float(np.corrcoef(df["attendance_pct"], df["overall_score"])[0][1])
    return round(corr, 4)


def top_students(df, n=5):
    top = df.nlargest(n, "overall_score")[["student_id", "name", "overall_score", "grade", "section"]]
    return top.reset_index(drop=True)


def bottom_students(df, n=5):
    bottom = df.nsmallest(n, "overall_score")[["student_id", "name", "overall_score", "grade", "section"]]
    return bottom.reset_index(drop=True)


def compute_statistics(df):
    results = {}
    results["overall_stats"] = compute_basic_stats(df["overall_score"])
    results["percentiles"] = compute_percentiles(df["overall_score"])
    results["grade_distribution"] = grade_distribution(df)
    results["subject_averages"] = subject_averages(df)
    results["section_performance"] = section_performance(df)
    results["monthly_averages"] = monthly_averages(df)
    results["attendance_score_corr"] = attendance_score_correlation(df)
    results["top_students"] = top_students(df)
    results["bottom_students"] = bottom_students(df)
    results["correlation_matrix"] = correlation_matrix(df)
    return results
