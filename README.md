# 500 Applicants in an Hour
# Analyzing Application Congestion and Preference Signaling in LinkedIn Job Markets

CECS 427 — Group 9

# Project Overview

This project investigates application congestion in online job markets, particularly how low-friction application mechanisms such as LinkedIn Easy Apply may incentivize widespread applications.

We analyze real-world LinkedIn job posting data and propose a limited priority-signaling mechanism to improve applicant-employer matching under constrained recruiter screening capacity.

# Course Concepts

- Graph theory and bipartite networks
- Degree centrality and degree distributions
- Game theory and strategic decision-making
- Matching markets
- Preference signaling and resource scarcity
- Deferred acceptance algorithm

# Dataset

LinkedIn Job Postings (2023–2024)
https://www.kaggle.com/datasets/arshkon/linkedin-job-postings

The original dataset contains 123,849 job postings. 23,320 contain recorded application counts and are used for volume analysis.

Download the dataset and place `postings.csv` inside `data/`:

```bash
curl -L -o data/linkedin.zip https://www.kaggle.com/api/v1/datasets/download/arshkon/linkedin-job-postings
unzip data/linkedin.zip postings.csv -d data/
```

The raw data is not committed (see `.gitignore`).

# Project Structure

```
.
├── analysis.py              dataset cleaning, statistics, working charts
├── simulation.py            synthetic matching market and priority-signaling experiments
├── scripts/make_figures.py  final report and slide figures
├── data/                    postings.csv and cleaned_postings.csv (not committed)
├── results/                 statistics and simulation outputs (CSV, JSON)
│   └── charts/              working charts from analysis.py and simulation.py
├── figures/                 final figures for the report and slides (PNG, 200 dpi)
├── docs/
│   ├── figure_captions.md   report captions and where each figure goes
│   └── slide3_data.md       slide 3 layout and speaker notes
└── requirements.txt         Python dependencies
```

# Installation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Running Analysis
python3 analysis.py


# Running Simulation
python3 simulation.py --capacity 5
python3 simulation.py --capacity 10
python3 simulation.py --capacity 15

Each scenario runs 100 trials using a fixed random seed for reproducibility.

# Building the Final Figures
python3 scripts/make_figures.py

Run this after `simulation.py` so the simulation figure picks up the latest results. It writes seven PNGs to `figures/`
and every number they quote to `results/figure_summary.json`, in about 5 seconds.

| File | Shows | Course topic |
|---|---|---|
| `fig1_applies_by_type.png` | Applications per posting by application type | Game theory, Braess |
| `fig2_applies_per_view.png` | Applications per 100 views by application type | Braess (friction) |
| `fig3_loglog_distribution.png` | Distribution of applications per posting, log-log | Power laws |
| `fig4_concentration.png` | Cumulative share of applications by posting rank | Power laws, matching |
| `fig5_remote_vs_onsite.png` | Remote vs. not-remote applications per posting | Matching (constricted sets) |
| `fig6_applies_per_hour.png` | Applications per hour since first listed (proxy) | Cascades |
| `fig7_simulation.png` | Preference satisfaction with vs. without signals | Matching markets, signaling |

Captions are in `docs/figure_captions.md`.

# Simulation Parameters

| Parameter | Value |
|---|---:|
| Applicants | 100 |
| Jobs | 10 |
| Applications per applicant | 5 |
| Priority signals per applicant | 2 |
| Screening capacities | 5, 10, 15 |
| Signaling bonus | 0.15 |
| Minimum qualification | 0.50 |
| Trials per scenario | 100 |
| Random seed | 42 |

# Key Findings

- The top 10% of analyzed postings receive 63.18% of recorded applications.
- Complex Onsite Apply postings receive 2.15 times as many recorded applications on average as Offsite Apply postings.
- Simple Onsite Apply postings receive approximately 31.3% more recorded applications on average than Offsite Apply postings, while Complex Onsite Apply postings receive 115.4% more. These findings support the hypothesis that on-platform application mechanisms may reinforce application congestion.
- Priority signaling produces the largest preference satisfaction improvement when screening capacity is most constrained.
- Under a screening capacity of five, preference satisfaction increases from 72.42 to 83.03, while average qualification scores decrease from 94.48 to 93.63.
- Both matching mechanisms maintain a 100% job fulfillment rate across all tested scenarios.
- On-platform applying converts more viewers: 19.2 applications per 100 views for Simple Onsite and 20.2 for Complex Onsite, against 14.3 for Offsite.
- Applications per posting follow a power law with exponent α ≈ 2.0 (fit on 5–200 applications); the most-applied posting received 967.
- Remote postings average 20.76 applications, 3.08× the 6.73 for postings not marked remote.

# Limitations

The dataset contains substantial missing application-count data: 100,529 of 123,849 postings (81.2%) have no `applies` value. Missingness is not random; only 11.5% of Offsite postings have a count, since LinkedIn cannot count applications submitted on a company's own site. Counts are a snapshot from March–April 2024, and observed associations do not establish causation.

Applications per hour (`fig6`) is a proxy. The data has no collection timestamp and none of the 1,073 closed postings have `applies`, so posting age is measured to the latest `listed_time` in the file. For postings 1–48 hours old, the median is 0.11 applications per hour and the fastest is 45; no posting in this snapshot reaches 500 in an hour.

The simulation uses synthetic applicants, hypothetical screening parameters, and assumed truthful preference signaling. Its results illustrate potential benefits rather than establish real-world effectiveness.

Priority signaling is intended to improve screening and matching outcomes, not directly reduce application volume.