import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import argparse

#parameters
NUM_APPLICANTS = 100
NUM_JOBS = 10
APPLICATIONS_PER_PERSON = 5
parser = argparse.ArgumentParser()

parser.add_argument(
    "--capacity",
    type=int,
    choices=[5, 10, 15],
    default=15
)

args = parser.parse_args()

SCREENING_CAPACITY = args.capacity
PRIORITY_TOKENS = 2
SIGNAL_BONUS = 0.15
MIN_QUALIFICATION = 0.5
NUM_TRIALS = 100

RESULTS_DIR = Path("results")
CHARTS_DIR = RESULTS_DIR / "charts"

CHARTS_DIR.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)


def generate_market():
    #random applicant qualifications
    qualifications = rng.beta(
        5, 2, (NUM_APPLICANTS, NUM_JOBS)
    )

    #random applicant preferences for jobs
    preferences = rng.random(
        (NUM_APPLICANTS, NUM_JOBS)
    )

    screening_scores = np.clip(qualifications + rng.normal(0, 0.15, qualifications.shape), 0, 1)

    applications = np.zeros((NUM_APPLICANTS, NUM_JOBS), dtype=bool)

    signals = np.zeros_like(applications)

    for applicant in range(NUM_APPLICANTS):
        ranked_jobs = np.argsort(preferences[applicant])[::-1]
        applications[applicant, ranked_jobs[:APPLICATIONS_PER_PERSON]] = True
        signals[applicant, ranked_jobs[:PRIORITY_TOKENS]] = True

    return (
        qualifications,
        preferences,
        screening_scores,
        applications,
        signals)


def match_market(market, use_signals=False):
    qualifications, preferences, scores, applications, signals = market

    #the recruuiters
    shortlists = {}

    for job in range(NUM_JOBS):
        candidates = np.where(applications[:, job])[0]

        ranking_scores = scores[candidates, job].copy()

        if use_signals:
            ranking_scores += (SIGNAL_BONUS * signals[candidates, job])

        ranked_candidates = candidates[np.argsort(-ranking_scores)]

        screened = ranked_candidates[:SCREENING_CAPACITY]

        qualified = screened[qualifications[screened, job] >= MIN_QUALIFICATION]

        #ranked applicants by rng qualifications
        shortlists[job] = list(
            qualified[np.argsort(-qualifications[qualified, job])])

    matches = {}
    next_candidate = np.zeros(NUM_JOBS, dtype=int)
    free_jobs = list(range(NUM_JOBS))

    while free_jobs:
        job = free_jobs.pop(0)

        if next_candidate[job] >= len(shortlists[job]):
            continue

        applicant = shortlists[job][next_candidate[job]]
        next_candidate[job] += 1

        if applicant not in matches:
            matches[applicant] = job

        else:
            current_job = matches[applicant]

            if (preferences[applicant, job] > preferences[applicant, current_job]):
                matches[applicant] = job
                free_jobs.append(current_job)
            else:
                free_jobs.append(job)

    preference_scores = [preferences[a, j] for a, j in matches.items()]

    qualification_scores = [qualifications[a, j] for a, j in matches.items()]

    return {
        "matches": len(matches),
        "preference_satisfaction": (
            np.mean(preference_scores) * 100
            if preference_scores else np.nan
        ),
        "qualification_score": (
            np.mean(qualification_scores) * 100
            if qualification_scores else np.nan
        ),
        "jobs_filled_pct": len(matches) / NUM_JOBS * 100
    }


#repeat experiment
results = []

for trial in range(NUM_TRIALS):
    market = generate_market()

    traditional = match_market(market, use_signals=False)

    priority = match_market(market, use_signals=True)

    results.append({"trial": trial + 1, "system": "Traditional", **traditional})

    results.append({"trial": trial + 1, "system": "Priority Signaling", **priority})


#summary
results_df = pd.DataFrame(results)

summary = results_df.groupby("system")[
    [
        "matches",
        "preference_satisfaction",
        "qualification_score",
        "jobs_filled_pct"
    ]
].mean()

summary = summary.reindex([
    "Traditional",
    "Priority Signaling"
])

print("=== SIMULATION PARAMETERS ===")
print(f"Applicants: {NUM_APPLICANTS}")
print(f"Jobs: {NUM_JOBS}")
print(f"Applications per applicant: {APPLICATIONS_PER_PERSON}")
print(f"Screening capacity: {SCREENING_CAPACITY}")
print(f"Priority tokens: {PRIORITY_TOKENS}")
print(f"Signal bonus: {SIGNAL_BONUS}")
print(f"Trials: {NUM_TRIALS}")

print("\n=== AVERAGE SIMULATION RESULTS ===")
print(summary.round(2).to_string())

print("\n=== DIFFERENCE: PRIORITY - TRADITIONAL ===")
print(
    (
        summary.loc["Priority Signaling"]
        - summary.loc["Traditional"]
    ).round(2).to_string()
)

#export
results_df.to_csv(
    RESULTS_DIR / f"simulation_trials_{SCREENING_CAPACITY}.csv",
    index=False
)

summary.to_csv(
    RESULTS_DIR / f"simulation_summary_{SCREENING_CAPACITY}.csv"
)

#comparison chart
metrics = [
    "preference_satisfaction",
    "qualification_score",
    "jobs_filled_pct"
]

labels = [
    "Preference\nSatisfaction",
    "Qualification\nScore",
    "Jobs\nFilled"
]

x = np.arange(len(metrics))
width = 0.35

fig, ax = plt.subplots(figsize=(9, 5))

bars1 = ax.bar(
    x - width / 2,
    summary.loc["Traditional", metrics],
    width,
    label="Traditional",
    color="#95A5A6"
)

bars2 = ax.bar(
    x + width / 2,
    summary.loc["Priority Signaling", metrics],
    width,
    label="Priority Signaling",
    color="#0077B5"
)

ax.bar_label(bars1, fmt="%.1f", padding=3)
ax.bar_label(bars2, fmt="%.1f", padding=3)

ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("Score (0–100)")
ax.set_title(
    f"Priority Signaling Simulation "
    f"(Screening Capacity: {SCREENING_CAPACITY})"
)
ax.set_ylim(0, 115)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend()

fig.tight_layout()

fig.savefig(
    CHARTS_DIR / f"simulation_comparison_{SCREENING_CAPACITY}.png",
    dpi=300
)

plt.close()

print("\nSimulation results and chart saved.")