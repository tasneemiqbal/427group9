# Slide 3 — The data (Tasneem)

## Layout

**Title:** 124K LinkedIn postings: applying on-platform means more applicants, piled onto fewer jobs

- **Left half:** `figures/fig1_applies_by_type.png`
- **Right half:** `figures/fig4_concentration.png`
- **Footer (small):** LinkedIn Job Postings 2023–24, Kaggle (arshkon). n = 23,320 postings with recorded applications.

Keep any text on the slide to the two takeaways:

- On-LinkedIn postings get **2.15×** the applications of offsite postings (Easy Apply: **+31%**)
- The top **10%** of postings get **63%** of all applications

## Speaker notes (about 60 seconds)

> Our data is about 124,000 LinkedIn job postings from 2023 and 2024. Each posting is tagged with how you apply:
> on LinkedIn, either Easy Apply or a longer on-site form, or offsite on the company's own website.
>
> On the left: when you can apply without leaving LinkedIn, postings get more applications. Complex on-site postings
> average 14 applications, more than double the 6.6 for offsite postings, and Easy Apply postings get about 31% more
> than offsite. Removing friction brings in more applicants.
>
> On the right: those applications aren't spread evenly. If you rank every posting by how many applications it got,
> the top 10% collect 63% of all applications. On a log-log plot this follows a power law, the same
> rich-get-richer pattern we saw with links on the web.
>
> So the flood is real, and it is concentrated. One caveat: only about 19% of postings have an application count,
> mostly because LinkedIn can't count applications sent on company websites, so we use those 23,000 postings.
>
> Manny and Randy will now walk through what these numbers mean for our model.

## Likely questions

- **Why is Complex Onsite higher than Easy Apply?** We don't know from this data; complex-onsite postings may be at
  larger companies or more popular roles. Both on-LinkedIn types beat offsite, which is the comparison our model needs.
- **Is this causal?** No. These are correlations. The game-theory model explains the mechanism; the data shows the
  pattern is consistent with it.
- **What about 500 applicants in an hour?** No posting in this snapshot hits that; the fastest gets about 45 an hour.
  The headline is the extreme case, and the data shows why: the flood lands on a small number of popular postings.
