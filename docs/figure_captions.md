# Figure captions

Data numbers come from `results/figure_summary.json` (written by `scripts/make_figures.py`); simulation numbers come from
Randy's `results/simulation_summary_{5,10,15}.csv` (written by `simulation.py`).
With a 4-page limit, the report should carry **Figures 1, 2 and 4** (Figures 1 and 2 can sit side by side at half width).
The rest are for the slides or can be cut.

| Figure | File | Use in |
| :--- | :--- | :--- |
| Figure 1 | `fig1_applies_by_type.png` | Report (Notation / Model, data findings) + slide 3 |
| Figure 2 | `fig4_concentration.png` | Report (Notation / Model) + slide 3 |
| Figure 3 | `fig3_loglog_distribution.png` | Slide 3 or 4 (power-law backup), report if space allows |
| — | `fig2_applies_per_view.png` | Slide 4 (Manny and Randy) |
| — | `fig5_remote_vs_onsite.png` | Slide 6 (Diego, constricted sets) |
| — | `fig6_applies_per_hour.png` | Slide 1 (Julia) or cut |
| Figure 4 | `fig7_simulation.png` | Report (Proposed Solution, simulation results) + slide 7 (Manny and Randy) |

---

**Figure 1. Applications per posting by application type.**
Postings where applicants apply on LinkedIn draw more applications than postings that send applicants to a company
site. Complex Onsite postings average 14.24 applications, 2.15× the 6.61 for Offsite postings, and Simple Onsite
(Easy Apply) postings average 8.68, 31% more than Offsite. Medians (black lines) are 2, 4 and 2. Based on the
23,320 of 123,849 postings with a recorded application count.

**Figure 2. Concentration of applications across postings.**
Postings are ranked from most to fewest applications. The top 10% of postings receive 63.18% of all recorded
applications, the top 1% receive 21.98%, and the bottom half receive 6.47%. The dotted line shows an equal spread.
Recruiters at a small set of popular postings absorb most of the flood.

**Figure 3. Distribution of applications per posting (log-log).**
Each point counts how many postings received exactly *x* applications. Between 5 and 200 applications the points
fall close to a straight line, log(y) = −2.00 · log(x) + c, the power-law signature of a rich-get-richer process
(Easley and Kleinberg, ch. 18). The most-applied posting received 967 applications.

**Applies per view by application type.** On-platform applying turns more viewers into applicants: 19.2 per 100 views
for Simple Onsite and 20.2 for Complex Onsite, against 14.3 for Offsite. Lower friction raises the application
rate, as in the Braess model where a cheaper route draws more traffic.

**Remote vs. not-remote postings.** Postings that allow remote work average 20.76 applications (median 6), 3.08× the
6.73 for postings not marked remote (median 2). Remote jobs draw from a national pool, so applicants crowd onto the
same postings, which is how constricted sets form.

**Applications per hour since listing.** For the 7,619 postings 1 to 48 hours old, the median posting gets 0.11
applications per hour, 9.6% get at least one per hour, and the fastest gets 45 per hour. This is a proxy: posting
age is measured to the end of data collection because the dataset has no scrape timestamp.

**Figure 4. Preference satisfaction with and without priority signals (simulation).**
Each applicant sends 5 applications and, in the signaling market, marks 2 as priority. When recruiters can screen
only 5 applications per job, preference satisfaction rises from 72.42 to 83.03 (+14.7%) with signals; the gain
shrinks to +5.3% at 10 and +2.6% at 15. Qualification scores barely move (94.48 to 93.63 at capacity 5) and every
job is filled in both markets, so signals improve who gets matched, not how many. Averages of 100 trials with 100
synthetic applicants and 10 jobs; the y-axis starts at 50.

## Sentence for the data limits paragraph

> Of 123,849 postings, 100,529 (81.2%) have no recorded application count, mostly Offsite postings whose
> applications happen on company sites; all application statistics use the remaining 23,320. Counts are a snapshot
> from March–April 2024, and differences between application types are correlations, not causal effects.
