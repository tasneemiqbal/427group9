import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/postings.csv")
RESULTS_DIR = Path("results")
CHARTS_DIR = RESULTS_DIR / "charts"

RESULTS_DIR.mkdir(exist_ok=True)
CHARTS_DIR.mkdir(exist_ok=True)

#OG dataset
df = pd.read_csv(DATA_PATH, low_memory=False)

columns = [
    "job_id",
    "title",
    "company_name",
    "applies",
    "views",
    "application_type",
    "formatted_experience_level",
    "remote_allowed",
    "sponsored",
    "original_listed_time"
]

data = df[columns].copy()

#just removes duplicates
data = data.drop_duplicates(subset="job_id")

#find missing experience labels
data["formatted_experience_level"] = (
    data["formatted_experience_level"].fillna("Unknown"))

#create new dataset
clean = data.dropna(subset=["applies"]).copy()

#remove invalid application counts
clean = clean[clean["applies"] >= 0].copy()
clean["applies"] = clean["applies"].astype(int)
clean["application_view_ratio"] = np.nan #application vs view ratio

valid_views = clean["views"].notna() & (clean["views"] > 0)

clean.loc[valid_views, "application_view_ratio"] = (
    clean.loc[valid_views, "applies"]
    / clean.loc[valid_views, "views"]
)





#PRINTS

print("=== DATA CLEANING SUMMARY ===")
print(f"Original records: {len(df):,}")
print(f"Unique records: {len(data):,}")
print(f"Usable application records: {len(clean):,}")
print(f"Excluded records: {len(data) - len(clean):,}")
print(f"Retention rate: {len(clean) / len(data):.2%}")

print("\n=== APPLICATION CONGESTION ===")

for threshold in [10, 25, 50, 100, 250, 500]:
    count = (clean["applies"] >= threshold).sum()
    percentage = count / len(clean) * 100

    print(
        f"At least {threshold:>3} applications: "
        f"{count:>6,} postings ({percentage:.2f}%)"
    )

print("\n=== APPLICATION CONCENTRATION ===")

ranked = clean.sort_values("applies", ascending=False)
total_applications = ranked["applies"].sum()

print(f"Total recorded applications: {total_applications:,}")

for fraction in [0.01, 0.05, 0.10, 0.20]:
    n = int(np.ceil(len(ranked) * fraction))
    top_applications = ranked.head(n)["applies"].sum()
    share = top_applications / total_applications * 100

    print(
        f"Top {fraction:.0%} of postings "
        f"receive {share:.2f}% of recorded applications"
    )

print("\n=== APPLICATION-TO-VIEW RATIO ===")
print(clean["application_view_ratio"].describe())

print(
    "Records with more applications than views:",
    (clean["application_view_ratio"] > 1).sum()
)

clean.to_csv("data/cleaned_postings.csv", index=False)

print("\nCleaned dataset saved successfully.")

print("\n=== CONGESTION BY APPLICATION TYPE ===")

for app_type in [
    "SimpleOnsiteApply",
    "ComplexOnsiteApply",
    "OffsiteApply"
]:
    group = clean[clean["application_type"] == app_type]

    print(f"\n{app_type}")
    print(f"Postings: {len(group):,}")
    print(f"Mean applications: {group['applies'].mean():.2f}")
    print(f"Median applications: {group['applies'].median():.2f}")

    for threshold in [25, 50, 100, 250]:
        count = (group["applies"] >= threshold).sum()
        percentage = count / len(group) * 100

        print(
            f"At least {threshold} applications: "
            f"{count:,} ({percentage:.2f}%)"
        )

print("\n=== APPLICATION TYPES IN TOP 10% ===")

top_10 = ranked.head(int(np.ceil(len(ranked) * 0.10)))

comparison = pd.DataFrame({
    "overall_pct":
        clean["application_type"].value_counts(normalize=True) * 100,
    "top_10_pct":
        top_10["application_type"].value_counts(normalize=True) * 100
}).fillna(0)

comparison["representation_ratio"] = (
    comparison["top_10_pct"] / comparison["overall_pct"]
)

print(comparison.round(3).to_string())



#Graphs for analysis

plt.rcParams.update({
    "figure.dpi": 150,
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False
})

#Chart 1: Application count distribution
plt.figure(figsize=(9, 5))

bins = np.logspace(
    0, np.log10(clean["applies"].max()), 40
)

plt.hist(
    clean["applies"],
    bins=bins,
    color="#0077B5",
    edgecolor="white"
)

plt.xscale("log")
plt.xlabel("Number of applications (log scale)")
plt.ylabel("Number of job postings")
plt.title("Distribution of LinkedIn Job Applications")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "application_distribution.png",
    dpi=300
)
plt.close()


#Chart 2: Application concentration
cumulative_share = (
    ranked["applies"].cumsum()
    / ranked["applies"].sum() * 100
)

posting_share = (
    np.arange(1, len(ranked) + 1)
    / len(ranked) * 100
)

plt.figure(figsize=(8, 5))

plt.plot(
    np.r_[0, posting_share],
    np.r_[0, cumulative_share],
    color="#0077B5",
    linewidth=2.5,
    label="Observed distribution"
)

plt.plot(
    [0, 100], [0, 100],
    linestyle="--",
    color="gray",
    label="Equal distribution"
)

plt.scatter(10, 63.18, color="#E67E22", zorder=5)

plt.annotate(
    "Top 10% receive 63.18%",
    xy=(10, 63.18),
    xytext=(23, 48),
    arrowprops={"arrowstyle": "->"}
)

plt.xlabel("Top percentage of job postings")
plt.ylabel("Cumulative share of applications (%)")
plt.title("Concentration of LinkedIn Job Applications")
plt.legend()
plt.xlim(0, 100)
plt.ylim(0, 100)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "application_concentration.png",
    dpi=300
)
plt.close()


#Chart 3: Applications by application type
types = [
    "SimpleOnsiteApply",
    "ComplexOnsiteApply",
    "OffsiteApply"
]

labels = [
    "Simple Onsite",
    "Complex Onsite",
    "Offsite"
]

type_stats = (
    clean.groupby("application_type")["applies"]
    .agg(["mean", "median"])
    .reindex(types)
)

x = np.arange(len(types))
width = 0.35

fig, ax = plt.subplots(figsize=(8, 5))

bars1 = ax.bar(
    x - width / 2,
    type_stats["mean"],
    width,
    label="Mean",
    color="#0077B5"
)

bars2 = ax.bar(
    x + width / 2,
    type_stats["median"],
    width,
    label="Median",
    color="#95A5A6"
)

ax.bar_label(bars1, fmt="%.2f", padding=3)
ax.bar_label(bars2, fmt="%.2f", padding=3)

ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("Applications per posting")
ax.set_title("Application Volume by Application Type")
ax.set_ylim(0, type_stats["mean"].max() * 1.25)
ax.legend()

fig.tight_layout()

fig.savefig(
    CHARTS_DIR / "applications_by_type.png",
    dpi=300
)
plt.close()


#Chart 4: Representation in congested postings
plot_data = comparison.reindex(types)

fig, ax = plt.subplots(figsize=(9, 5))

bars1 = ax.bar(
    x - width / 2,
    plot_data["overall_pct"],
    width,
    label="Overall sample",
    color="#95A5A6"
)

bars2 = ax.bar(
    x + width / 2,
    plot_data["top_10_pct"],
    width,
    label="Top 10% of postings",
    color="#0077B5"
)

ax.bar_label(bars1, fmt="%.1f%%", padding=3)
ax.bar_label(bars2, fmt="%.1f%%", padding=3)

ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("Percentage of postings")
ax.set_title("Application Types Among High-Volume Postings")
ax.set_ylim(0, 85)
ax.legend()

fig.tight_layout()

fig.savefig(
    CHARTS_DIR / "congestion_by_type.png",
    dpi=300
)
plt.close()

type_stats.to_csv(
    RESULTS_DIR / "application_type_statistics.csv"
)

comparison.to_csv(
    RESULTS_DIR / "congestion_comparison.csv"
)

print("\n=== VISUALIZATIONS COMPLETE ===")
print(f"Charts saved to: {CHARTS_DIR}")
print(f"Statistics saved to: {RESULTS_DIR}")