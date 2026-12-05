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

Download dataset and place `postings.csv` inside `data/` directory.

# Project Structure

`analysis.py` — Dataset cleaning, statistical analysis, and empirical visualizations.
`simulation.py` — Synthetic matching market and priority-signaling experiments.
`data/` — Raw and cleaned datasets.
`results/` — Experimental results and summary statistics.
`results/charts/` — Generated visualizations.
`research/` — Supporting academic research.
`requirements.txt` — Python dependencies.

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

# Limitations

The dataset contains substantial missing application-count data, and observed associations do not establish causation.

The simulation uses synthetic applicants, hypothetical screening parameters, and assumed truthful preference signaling. Its results illustrate potential benefits rather than establish real-world effectiveness.

Priority signaling is intended to improve screening and matching outcomes, not directly reduce application volume.