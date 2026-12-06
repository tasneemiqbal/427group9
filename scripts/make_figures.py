"""Build the clean report and slide figures for CECS 427 Group 9.

Reads data/postings.csv (LinkedIn Job Postings 2023-2024, arshkon on Kaggle)
and writes:
  figures/fig1_applies_by_type.png      Analysis 1: applications per posting by application type
  figures/fig2_applies_per_view.png     Analysis 2: applies / views by application type
  figures/fig3_loglog_distribution.png  Analysis 3: log-log distribution of applications per posting
  figures/fig4_concentration.png        Analysis 4: share of applications to the top X% of postings
  figures/fig5_remote_vs_onsite.png     Analysis 5: remote vs. not-remote applications per posting
  figures/fig6_applies_per_hour.png     Analysis 6: applications per hour since listing (proxy)
  figures/fig7_simulation.png           Simulation: preference satisfaction with vs. without signals
                                        (reads results/simulation_summary_{5,10,15}.csv from simulation.py)
  results/figure_summary.json           Every number quoted in the captions

Run from the repo root:  python scripts/make_figures.py
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "postings.csv"
FIG = ROOT / "figures"
RES = ROOT / "results"

# One color per application type, kept fixed across every chart.
TYPES = ["SimpleOnsiteApply", "ComplexOnsiteApply", "OffsiteApply"]
LABELS = {
    "SimpleOnsiteApply": "Simple Onsite\n(Easy Apply)",
    "ComplexOnsiteApply": "Complex Onsite\n(on LinkedIn)",
    "OffsiteApply": "Offsite\n(company site)",
}
COLORS = {
    "SimpleOnsiteApply": "#257de0",  # blue
    "ComplexOnsiteApply": "#f47230",  # orange
    "OffsiteApply": "#00b894",  # aqua
}
TEXT = "#191919"
TEXT_2 = "#666666"
GRID = "#e6e6e6"

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.size": 11,
        "axes.edgecolor": GRID,
        "axes.labelcolor": TEXT_2,
        "axes.titlecolor": TEXT,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": TEXT_2,
        "ytick.color": TEXT_2,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "figure.dpi": 100,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "savefig.facecolor": "white",
    }
)


def source_note(ax, text: str) -> None:
    ax.annotate(
        text,
        xy=(0, -0.2),
        xycoords="axes fraction",
        fontsize=8.5,
        color=TEXT_2,
        va="top",
    )


def bar_pair(ax, labels, means, medians, colors):
    """Mean as the bar, median as a dark tick, values labeled above."""
    x = np.arange(len(labels))
    ax.bar(x, means, width=0.55, color=colors, edgecolor="white", linewidth=2)
    for xi, m, md in zip(x, means, medians):
        ax.hlines(md, xi - 0.275, xi + 0.275, color=TEXT, linewidth=2)
        ax.text(xi, m, f"{m:.1f}", ha="center", va="bottom", fontsize=11, color=TEXT, fontweight="bold")
    ax.set_xticks(x, labels)
    ax.grid(axis="x", visible=False)


def make_simulation_figure() -> None:
    """Grouped bars of preference satisfaction, no signals vs. signals, at each screening capacity."""
    caps = [5, 10, 15]
    rows = []
    for c in caps:
        f = RES / f"simulation_summary_{c}.csv"
        if not f.exists():
            print(f"Skipping fig7: {f} not found (run simulation.py --capacity {c}).")
            return
        t = pd.read_csv(f).set_index("system")
        rows.append((c, t.loc["Traditional", "preference_satisfaction"], t.loc["Priority Signaling", "preference_satisfaction"]))

    no_sig = "#9c9c9c"
    sig = COLORS["SimpleOnsiteApply"]
    fig, ax = plt.subplots(figsize=(7, 4.4))
    x = np.arange(len(caps))
    w = 0.36
    ax.bar(x - w / 2, [r[1] for r in rows], w, color=no_sig, edgecolor="white", linewidth=2, label="No signals")
    ax.bar(x + w / 2, [r[2] for r in rows], w, color=sig, edgecolor="white", linewidth=2, label="2 priority signals")
    for xi, (_, base, withs) in zip(x, rows):
        ax.text(xi - w / 2, base, f"{base:.1f}", ha="center", va="bottom", fontsize=10, color=TEXT)
        ax.text(xi + w / 2, withs, f"{withs:.1f}", ha="center", va="bottom", fontsize=10, color=TEXT, fontweight="bold")
        ax.text(xi, 89, f"+{(withs - base) / base * 100:.1f}%", ha="center", fontsize=10.5, color=TEXT)
    ax.set_xticks(x, [f"{c} per job" for c in caps])
    ax.set_xlabel("Applications a recruiter can screen")
    ax.set_ylabel("Preference satisfaction (0–100)")
    ax.set_ylim(50, 98)
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.0), frameon=False, ncol=2, fontsize=9.5)
    ax.set_title("Signals help most when recruiters can read the fewest")
    source_note(ax, "Simulation: 100 applicants, 10 jobs, 5 applications each, 100 trials per setting. Y-axis starts at 50.")
    fig.savefig(FIG / "fig7_simulation.png")
    plt.close(fig)


def main() -> None:
    FIG.mkdir(exist_ok=True)
    RES.mkdir(exist_ok=True)
    make_simulation_figure()
    if not DATA.exists():
        raise SystemExit(f"Missing {DATA}. Download postings.csv into data/ (see README).")

    df = pd.read_csv(DATA)
    total_rows = len(df)
    a = df[df["applies"].notna()].copy()
    kept = len(a)
    s = {
        "total_postings": total_rows,
        "postings_with_applies": kept,
        "postings_dropped_missing_applies": total_rows - kept,
        "pct_dropped": round(100 * (total_rows - kept) / total_rows, 1),
    }

    # ---- Analysis 1: applications per posting by type -----------------------
    g = a[a["application_type"].isin(TYPES)].groupby("application_type")["applies"]
    stats = g.agg(["mean", "median", "count"]).reindex(TYPES)
    all_counts = df["application_type"].value_counts()
    s["by_type"] = {
        t: {
            "postings": int(all_counts.get(t, 0)),
            "with_applies": int(stats.loc[t, "count"]),
            "mean_applies": round(float(stats.loc[t, "mean"]), 2),
            "median_applies": float(stats.loc[t, "median"]),
        }
        for t in TYPES
    }
    off = stats.loc["OffsiteApply", "mean"]
    s["ratio_complex_vs_offsite"] = round(float(stats.loc["ComplexOnsiteApply", "mean"] / off), 2)
    s["ratio_simple_vs_offsite"] = round(float(stats.loc["SimpleOnsiteApply", "mean"] / off), 3)

    fig, ax = plt.subplots(figsize=(7, 4.4))
    bar_pair(ax, [LABELS[t] for t in TYPES], stats["mean"], stats["median"], [COLORS[t] for t in TYPES])
    ax.set_ylabel("Applications per posting")
    ax.set_title("On-LinkedIn applying draws more applications per posting")
    ax.text(
        0.99, 0.80, "Bar = mean    — = median", transform=ax.transAxes,
        ha="right", va="top", fontsize=9, color=TEXT_2,
    )
    source_note(ax, f"Postings with recorded applies (n = {kept:,} of {total_rows:,}). Source: LinkedIn Job Postings 2023–24 (Kaggle).")
    fig.savefig(FIG / "fig1_applies_by_type.png")
    plt.close(fig)

    # ---- Analysis 2: applies / views ---------------------------------------
    v = a[(a["views"] > 0) & a["application_type"].isin(TYPES)].copy()
    v["conv"] = v["applies"] / v["views"]
    cs = v.groupby("application_type")["conv"].agg(["mean", "median", "count"]).reindex(TYPES)
    s["applies_per_view"] = {
        t: {"mean": round(float(cs.loc[t, "mean"]), 3), "median": round(float(cs.loc[t, "median"]), 3)} for t in TYPES
    }
    fig, ax = plt.subplots(figsize=(7, 4.4))
    x = np.arange(len(TYPES))
    ax.bar(x, cs["mean"] * 100, width=0.55, color=[COLORS[t] for t in TYPES], edgecolor="white", linewidth=2)
    for xi, m in zip(x, cs["mean"] * 100):
        ax.text(xi, m, f"{m:.1f}%", ha="center", va="bottom", fontsize=11, color=TEXT, fontweight="bold")
    ax.set_xticks(x, [LABELS[t] for t in TYPES])
    ax.grid(axis="x", visible=False)
    ax.set_ylabel("Applications per 100 views (mean)")
    ax.set_title("Less friction: more viewers turn into applicants")
    source_note(ax, f"Postings with recorded applies and views (n = {len(v):,}).")
    fig.savefig(FIG / "fig2_applies_per_view.png")
    plt.close(fig)

    # ---- Analysis 3: log-log distribution ----------------------------------
    counts = a["applies"].astype(int).value_counts().sort_index()
    xs, ys = counts.index.values, counts.values
    # Fit log10(y) = -alpha*log10(x) + c on the body (5..200 applies): below 5 the curve bends,
    # above 200 most counts are 0 or 1 and the points are too sparse to fit.
    FIT_LO, FIT_HI = 5, 200
    m = (xs >= FIT_LO) & (xs <= FIT_HI)
    slope, intercept = np.polyfit(np.log10(xs[m]), np.log10(ys[m]), 1)
    s["powerlaw_alpha"] = round(float(-slope), 2)
    s["max_applies"] = int(a["applies"].max())

    fig, ax = plt.subplots(figsize=(7, 4.6))
    ax.scatter(xs, ys, s=22, color=COLORS["SimpleOnsiteApply"], edgecolor="white", linewidth=0.6, zorder=3)
    xf = np.logspace(np.log10(FIT_LO), np.log10(FIT_HI), 50)
    ax.plot(xf, 10 ** intercept * xf**slope, color=TEXT, linewidth=2, linestyle="--", zorder=4)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Applications on a posting (log scale)")
    ax.set_ylabel("Number of postings (log scale)")
    ax.set_title("A few postings get most of the applications")
    ax.text(
        30, 10 ** intercept * 30**slope * 4,
        f"fit: log(y) = −{-slope:.2f} · log(x) + c", fontsize=10, color=TEXT,
    )
    source_note(ax, f"Each dot = how many postings received exactly x applications (n = {kept:,} postings). Dashed line fit on 5 ≤ x ≤ 200.")
    fig.savefig(FIG / "fig3_loglog_distribution.png")
    plt.close(fig)

    # ---- Analysis 4: concentration (Lorenz-style curve) ---------------------
    srt = np.sort(a["applies"].values)[::-1]
    cum = np.cumsum(srt) / srt.sum()
    k10 = int(np.ceil(len(srt) * 0.10))
    s["top10_share_pct"] = round(float(cum[k10 - 1] * 100), 2)
    s["top1_share_pct"] = round(float(cum[int(np.ceil(len(srt) * 0.01)) - 1] * 100), 2)
    s["bottom50_share_pct"] = round(float((1 - cum[int(np.ceil(len(srt) * 0.50)) - 1]) * 100), 2)

    fig, ax = plt.subplots(figsize=(7, 4.4))
    pct = np.arange(1, len(srt) + 1) / len(srt) * 100
    ax.plot(pct, cum * 100, color=COLORS["SimpleOnsiteApply"], linewidth=2.5)
    ax.plot([0, 100], [0, 100], color=TEXT_2, linewidth=1, linestyle=":")
    ax.scatter([10], [s["top10_share_pct"]], s=60, color=COLORS["SimpleOnsiteApply"], edgecolor="white", linewidth=2, zorder=5)
    ax.annotate(
        f"Top 10% of postings\nget {s['top10_share_pct']:.1f}% of applications",
        xy=(10, s["top10_share_pct"]), xytext=(22, 45), fontsize=10.5, color=TEXT,
        arrowprops=dict(arrowstyle="-", color=TEXT_2, linewidth=1),
    )
    ax.text(62, 55, "Equal spread", color=TEXT_2, fontsize=9, rotation=28)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 101)
    ax.set_xlabel("Postings, ranked from most to fewest applications (%)")
    ax.set_ylabel("Cumulative share of applications (%)")
    ax.set_title("Applications pile onto a small set of postings")
    source_note(ax, f"n = {kept:,} postings with recorded applies.")
    fig.savefig(FIG / "fig4_concentration.png")
    plt.close(fig)

    # ---- Analysis 5: remote vs. not remote ---------------------------------
    a["remote"] = a["remote_allowed"].fillna(0).astype(int)
    rs = a.groupby("remote")["applies"].agg(["mean", "median", "count"]).reindex([1, 0])
    s["remote"] = {
        "remote_mean": round(float(rs.loc[1, "mean"]), 2),
        "remote_median": float(rs.loc[1, "median"]),
        "remote_n": int(rs.loc[1, "count"]),
        "not_remote_mean": round(float(rs.loc[0, "mean"]), 2),
        "not_remote_median": float(rs.loc[0, "median"]),
        "not_remote_n": int(rs.loc[0, "count"]),
        "ratio": round(float(rs.loc[1, "mean"] / rs.loc[0, "mean"]), 2),
    }
    fig, ax = plt.subplots(figsize=(6, 4.4))
    bar_pair(
        ax,
        [f"Remote allowed\n(n = {int(rs.loc[1, 'count']):,})", f"Not marked remote\n(n = {int(rs.loc[0, 'count']):,})"],
        rs["mean"], rs["median"], ["#257de0", "#84b9f3"],
    )
    ax.set_ylabel("Applications per posting")
    ax.set_title("Remote postings draw about 3× the applications")
    ax.text(0.99, 0.97, "Bar = mean    — = median", transform=ax.transAxes, ha="right", va="top", fontsize=9, color=TEXT_2)
    source_note(ax, "Postings with no remote_allowed value are counted as not remote.")
    fig.savefig(FIG / "fig5_remote_vs_onsite.png")
    plt.close(fig)

    # ---- Analysis 6: applications per hour since listing (proxy) -----------
    # The dataset has no scrape timestamp, and none of the closed postings have applies,
    # so a posting's age is measured from original_listed_time to the latest listed_time
    # in the file (the end of collection). Limited to postings 1-48 hours old.
    snap = df["listed_time"].max()
    a["age_h"] = (snap - a["original_listed_time"]) / 3.6e6
    r = a[(a["age_h"] >= 1) & (a["age_h"] <= 48)].copy()
    r["per_hour"] = r["applies"] / r["age_h"]
    s["per_hour"] = {
        "n": int(len(r)),
        "median": round(float(r["per_hour"].median()), 3),
        "mean": round(float(r["per_hour"].mean()), 3),
        "pct_at_least_1_per_hour": round(float((r["per_hour"] >= 1).mean() * 100), 1),
        "pct_at_least_10_per_hour": round(float((r["per_hour"] >= 10).mean() * 100), 2),
        "max": round(float(r["per_hour"].max()), 1),
        "collection_end": str(pd.to_datetime(snap, unit="ms")),
    }
    fig, ax = plt.subplots(figsize=(7, 4.4))
    bins = np.logspace(np.log10(0.02), np.log10(50), 16)
    ax.hist(r["per_hour"], bins=bins, color=COLORS["SimpleOnsiteApply"], edgecolor="white", linewidth=1)
    ax.set_xscale("log")
    ax.axvline(r["per_hour"].median(), color=TEXT, linewidth=1.5, linestyle="--")
    ax.text(r["per_hour"].median() * 1.15, ax.get_ylim()[1] * 0.92, f"median {r['per_hour'].median():.2f}/hr", fontsize=10, color=TEXT)
    ax.text(
        0.98, 0.55,
        f"{s['per_hour']['pct_at_least_1_per_hour']}% get ≥ 1 per hour\nfastest: {r['per_hour'].max():.0f} per hour",
        transform=ax.transAxes, ha="right", fontsize=10, color=TEXT,
    )
    ax.set_xlabel("Applications per hour since first listed (log scale)")
    ax.set_ylabel("Number of postings")
    ax.set_title("Most postings fill slowly; a few are flooded")
    ax.grid(axis="x", visible=False)
    source_note(ax, f"Proxy: age = end of data collection − first listed time. Postings 1–48 h old (n = {len(r):,}).")
    fig.savefig(FIG / "fig6_applies_per_hour.png")
    plt.close(fig)

    (RES / "figure_summary.json").write_text(json.dumps(s, indent=2))
    print(json.dumps(s, indent=2))


if __name__ == "__main__":
    main()
