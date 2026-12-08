# 500 Applicants in an Hour

### Application congestion and priority signaling in LinkedIn job markets

**CECS 427 · Group 9** · Julia · Randy · Manny · Tasneem · Bighani · Diego · Steven

> **Thesis.** Easy Apply turns job searching into a Prisoner's Dilemma: mass applying is every candidate's dominant
> strategy, which floods recruiters and lowers match quality for everyone. Using 124K LinkedIn postings, we show this
> congestion in real data and propose a limited **priority-signal** mechanism, already proven in the economics job
> market, that brings meaningful information back to applications.

<p align="center">
  <img src="figures/fig1_applies_by_type.png" width="49%" alt="Applications per posting by application type">
  <img src="figures/fig4_concentration.png" width="49%" alt="Top 10% of postings get 63% of applications">
</p>

---

## Key findings at a glance

| | Finding |
| :--- | :--- |
| **63.18%** | of recorded applications go to the top 10% of postings |
| **2.15×** | more applications on Complex Onsite postings than Offsite (Easy Apply: **+31.3%**) |
| **19–20 vs. 14** | applications per 100 views, on-LinkedIn vs. offsite: less friction, more applicants |
| **α ≈ 2.0** | power-law exponent of applications per posting; the busiest posting got 967 |
| **+14.7%** | preference satisfaction with 2 priority signals when recruiters screen 5 per job (72.42 → 83.03) |
| **< 1%** | drop in qualification score with signals (94.48 → 93.63); 100% of jobs filled either way |

## Contents

- [Course concepts](#course-concepts)
- [Quick start](#quick-start)
- [Figures](#figures)
- [Dataset](#dataset)
- [Simulation](#simulation)
- [Repository structure](#repository-structure)
- [Limitations](#limitations)

## Course concepts

| Concept | Question it answers | Where |
| :--- | :--- | :--- |
| **Game theory**: Prisoner's Dilemma, Nash equilibrium | Why does everyone mass apply even though it hurts everyone? | Report: Model |
| **Network traffic**: Braess's Paradox | How can making applying easier make hiring worse? | Report: Model; Fig 1, 2 |
| **Matching markets**: bipartite graphs, constricted sets, deferred acceptance | Why do good applicants and open jobs miss each other? | `simulation.py`; Fig 5, 7 |
| **Information cascades**: herding, Bayes' rule | Why does a free application say so little? | Report: Proposed Solution; Fig 6 |
| **Power laws**: rich-get-richer | Is the flood spread evenly or concentrated? | `analysis.py`; Fig 3, 4 |

## Quick start

```bash
# 1. Set up
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. Get the data (about 165 MB zipped)
curl -L -o data/linkedin.zip https://www.kaggle.com/api/v1/datasets/download/arshkon/linkedin-job-postings
unzip data/linkedin.zip postings.csv -d data/

# 3. Run everything
python3 analysis.py                      # cleaning, statistics, working charts
python3 simulation.py --capacity 5       # priority-signal simulation, one run per
python3 simulation.py --capacity 10      #   recruiter screening capacity
python3 simulation.py --capacity 15
python3 scripts/make_figures.py          # final report and slide figures
```

Every number in the report and slides is reproduced by these commands.

## Figures

Final figures live in [`figures/`](figures/) (PNG, 200 dpi). Captions and report placement are in
[`docs/figure_captions.md`](docs/figure_captions.md).

| | | |
| :---: | :---: | :---: |
| <img src="figures/fig1_applies_by_type.png" width="280"> | <img src="figures/fig2_applies_per_view.png" width="280"> | <img src="figures/fig3_loglog_distribution.png" width="280"> |
| **1.** Applications by application type | **2.** Applications per 100 views | **3.** Log-log distribution (power law) |
| <img src="figures/fig4_concentration.png" width="280"> | <img src="figures/fig5_remote_vs_onsite.png" width="280"> | <img src="figures/fig6_applies_per_hour.png" width="280"> |
| **4.** Concentration: top 10% get 63% | **5.** Remote vs. not remote | **6.** Applications per hour (proxy) |
| <img src="figures/fig7_simulation.png" width="280"> | | |
| **7.** Simulation: signals vs. no signals | | |

## Dataset

[LinkedIn Job Postings (2023–2024)](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings) by arshkon on
Kaggle: **123,849** postings, of which **23,320** have a recorded application count and are used for volume analysis.
The raw data is not committed (see `.gitignore`).

| `application_type` | Meaning | Postings | With `applies` | Mean applies | Median |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `SimpleOnsiteApply` | Easy Apply on LinkedIn | 8,192 | 1,947 | 8.68 | 2 |
| `ComplexOnsiteApply` | Longer application form on LinkedIn | 31,049 | 11,638 | 14.24 | 4 |
| `OffsiteApply` | Redirects to the company's site | 84,607 | 9,734 | 6.61 | 2 |

## Simulation

`simulation.py` builds a synthetic job market and compares two systems over 100 trials:

- **Traditional.** Recruiters screen applicants by a noisy qualification score.
- **Priority signaling.** Each applicant marks their top 2 applications as priority, and recruiters give signaled
  applicants a ranking bonus.

Jobs and applicants are then matched with job-proposing deferred acceptance.

| Parameter | Value |
| :--- | ---: |
| Applicants | 100 |
| Jobs | 10 |
| Applications per applicant | 5 |
| Priority signals per applicant | 2 |
| Screening capacities | 5, 10, 15 |
| Signaling bonus | 0.15 |
| Minimum qualification | 0.50 |
| Trials per scenario | 100 |
| Random seed | 42 |

| Screening capacity | Preference satisfaction, no signals → signals | Gain |
| :--- | :--- | ---: |
| 5 per job | 72.42 → 83.03 | +14.7% |
| 10 per job | 72.32 → 76.17 | +5.3% |
| 15 per job | 72.05 → 73.91 | +2.6% |

Signals help most when recruiters can read the fewest applications.

## Repository structure

```
.
├── analysis.py              dataset cleaning, statistics, working charts
├── simulation.py            synthetic matching market and priority-signaling experiments
├── scripts/
│   └── make_figures.py      final report and slide figures
├── figures/                 final figures for the report and slides
├── results/                 statistics and simulation outputs (CSV, JSON)
│   └── charts/              working charts from analysis.py and simulation.py
├── docs/
│   ├── figure_captions.md   report captions and where each figure goes
│   └── slide3_data.md       slide 3 layout and speaker notes
├── data/                    postings.csv goes here (not committed)
└── requirements.txt         Python dependencies
```

## Limitations

- **Missing data.** 100,529 of 123,849 postings (81.2%) have no `applies` value. Missingness is not random: only
  11.5% of Offsite postings have a count, since LinkedIn cannot count applications submitted on a company's own site.
- **Snapshot, not final counts.** Counts come from March–April 2024 and were recorded while postings were still open.
- **Correlation, not causation.** Postings using on-LinkedIn applying may differ in other ways (company size, role type).
- **Applications per hour is a proxy.** The data has no collection timestamp, so posting age is measured to the latest
  `listed_time` in the file. For postings 1–48 hours old, the median is 0.11 applications per hour and the fastest is
  45; no posting in this snapshot reaches 500 in an hour.
- **Synthetic simulation.** Applicants, screening parameters and truthful signaling are assumed. The results show
  potential benefits rather than real-world effectiveness, and signaling is meant to improve matching, not reduce
  application volume.
