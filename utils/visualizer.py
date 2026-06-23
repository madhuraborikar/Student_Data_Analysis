import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os


SUBJECTS = ["Math", "Science", "English", "History", "Computer Science"]
MONTHS = ["January", "February", "March", "April", "May", "June"]
OUTPUT_DIR = "outputs"

COLORS = {
    "A": "#2ecc71",
    "B": "#3498db",
    "C": "#f39c12",
    "D": "#e67e22",
    "F": "#e74c3c",
}

SECTION_COLORS = ["#3498db", "#e74c3c", "#2ecc71", "#9b59b6"]


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def plot_score_distribution(df):
    ensure_output_dir()
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.hist(df["overall_score"], bins=20, color="#3498db", edgecolor="white", linewidth=0.8)
    ax.axvline(df["overall_score"].mean(), color="#e74c3c", linewidth=2, linestyle="--", label="Mean: " + str(round(df["overall_score"].mean(), 1)))
    ax.axvline(df["overall_score"].median(), color="#2ecc71", linewidth=2, linestyle="--", label="Median: " + str(round(df["overall_score"].median(), 1)))

    ax.set_title("Distribution of Overall Student Scores", fontsize=16, fontweight="bold", pad=15)
    ax.set_xlabel("Overall Score", fontsize=13)
    ax.set_ylabel("Number of Students", fontsize=13)
    ax.legend(fontsize=11)
    ax.grid(axis="y", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "score_distribution.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print("Saved: " + path)


def plot_subject_comparison(df):
    ensure_output_dir()
    fig, ax = plt.subplots(figsize=(12, 7))

    data = [df[subject].dropna().values for subject in SUBJECTS]
    bp = ax.boxplot(data, patch_artist=True, notch=False, vert=True,
                    medianprops=dict(color="black", linewidth=2))

    box_colors = ["#3498db", "#2ecc71", "#e74c3c", "#f39c12", "#9b59b6"]
    for patch, color in zip(bp["boxes"], box_colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.75)

    ax.set_xticks(range(1, len(SUBJECTS) + 1))
    ax.set_xticklabels(SUBJECTS, fontsize=12)
    ax.set_title("Subject-wise Score Comparison", fontsize=16, fontweight="bold", pad=15)
    ax.set_xlabel("Subject", fontsize=13)
    ax.set_ylabel("Score", fontsize=13)
    ax.grid(axis="y", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "subject_comparison.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print("Saved: " + path)


def plot_attendance_vs_score(df):
    ensure_output_dir()
    fig, ax = plt.subplots(figsize=(10, 7))

    grade_list = df["grade"].tolist()
    for i, row in df.iterrows():
        color = COLORS.get(row["grade"], "#999999")
        ax.scatter(row["attendance_pct"], row["overall_score"], color=color, alpha=0.65, s=40, edgecolors="none")

    x = df["attendance_pct"].values
    y = df["overall_score"].values
    coeffs = np.polyfit(x, y, 1)
    poly = np.poly1d(coeffs)
    x_line = np.linspace(x.min(), x.max(), 200)
    ax.plot(x_line, poly(x_line), color="#2c3e50", linewidth=2, linestyle="--", label="Trend Line")

    legend_patches = [mpatches.Patch(color=COLORS[g], label="Grade " + g) for g in ["A", "B", "C", "D", "F"]]
    legend_patches.append(plt.Line2D([0], [0], color="#2c3e50", linewidth=2, linestyle="--", label="Trend Line"))
    ax.legend(handles=legend_patches, fontsize=10, loc="upper left")

    ax.set_title("Attendance vs Overall Score", fontsize=16, fontweight="bold", pad=15)
    ax.set_xlabel("Attendance (%)", fontsize=13)
    ax.set_ylabel("Overall Score", fontsize=13)
    ax.grid(alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "attendance_vs_score.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print("Saved: " + path)


def plot_grade_distribution(df):
    ensure_output_dir()
    fig, ax = plt.subplots(figsize=(8, 8))

    grade_counts = df["grade"].value_counts()
    grades = [g for g in ["A", "B", "C", "D", "F"] if g in grade_counts.index]
    counts = [grade_counts[g] for g in grades]
    colors = [COLORS[g] for g in grades]

    explode = [0.04] * len(grades)
    wedges, texts, autotexts = ax.pie(
        counts,
        labels=grades,
        autopct="%1.1f%%",
        colors=colors,
        explode=explode,
        startangle=140,
        textprops={"fontsize": 13}
    )
    for autotext in autotexts:
        autotext.set_fontweight("bold")

    ax.set_title("Grade Distribution of Students", fontsize=16, fontweight="bold", pad=20)

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "grade_distribution.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print("Saved: " + path)


def plot_monthly_trend(df):
    ensure_output_dir()
    fig, ax = plt.subplots(figsize=(11, 6))

    sections = sorted(df["section"].unique())
    for idx, section in enumerate(sections):
        subset = df[df["section"] == section]
        monthly_means = [subset[month].mean() for month in MONTHS]
        color = SECTION_COLORS[idx % len(SECTION_COLORS)]
        ax.plot(MONTHS, monthly_means, marker="o", linewidth=2.2, markersize=7,
                label="Section " + section, color=color)

    overall_means = [df[month].mean() for month in MONTHS]
    ax.plot(MONTHS, overall_means, marker="s", linewidth=2.5, markersize=8,
            label="All Sections", color="#2c3e50", linestyle="--")

    ax.set_title("Monthly Score Trend by Section", fontsize=16, fontweight="bold", pad=15)
    ax.set_xlabel("Month", fontsize=13)
    ax.set_ylabel("Average Score", fontsize=13)
    ax.legend(fontsize=11)
    ax.grid(alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "monthly_trend.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print("Saved: " + path)


def plot_correlation_heatmap(df):
    ensure_output_dir()
    corr = df[SUBJECTS].corr().values
    n = len(SUBJECTS)

    fig, ax = plt.subplots(figsize=(9, 7))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1, aspect="auto")
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels(SUBJECTS, rotation=30, ha="right", fontsize=10)
    ax.set_yticklabels(SUBJECTS, fontsize=10)

    for i in range(n):
        for j in range(n):
            val = round(corr[i][j], 2)
            text_color = "white" if abs(val) > 0.6 else "black"
            ax.text(j, i, str(val), ha="center", va="center",
                    fontsize=10, fontweight="bold", color=text_color)

    ax.set_title("Subject Score Correlation Heatmap", fontsize=16, fontweight="bold", pad=15)
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "heatmap_correlation.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print("Saved: " + path)


def plot_all_charts(df):
    print("\nGenerating visualizations...")
    plot_score_distribution(df)
    plot_subject_comparison(df)
    plot_attendance_vs_score(df)
    plot_grade_distribution(df)
    plot_monthly_trend(df)
    plot_correlation_heatmap(df)
    print("All charts saved to: " + OUTPUT_DIR + "/")
