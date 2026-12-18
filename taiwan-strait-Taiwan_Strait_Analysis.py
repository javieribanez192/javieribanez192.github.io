"""Reproduce figures 1–4 of the Taiwan Strait assessment.
Install: pip install pandas matplotlib
Run: python Taiwan_Strait_Analysis.py [--records /path/to/records.csv]
Without raw data, uses the published monthly aggregates to reproduce charts.
"""
from pathlib import Path
import argparse
import calendar
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

ROOT = Path(__file__).resolve().parent
FIELDS = ["aircraft_total", "median_line_cross", "ships_total"]
EXPECTED = {2025: [4817, 3311, 2570], 2026: [2482, 1401, 3151]}
WINDOWS = [("2026-09-23", "2026-10-22", [230, 133, 368]),
           ("2026-10-23", "2026-11-21", [284, 117, 306])]

def aggregate(path):
    d = pd.read_csv(path, parse_dates=["date"])
    assert d.date.is_unique and d.date.notna().all(), "Invalid/duplicate dates"
    assert d[FIELDS].notna().all().all(), "Missing counts"
    assert (d[FIELDS] >= 0).all().all(), "Negative counts"
    frames = []
    for year in (2025, 2026):
        start, end = f"{year}-01-01", f"{year}-11-21"
        part = d[d.date.between(start, end)].copy()
        assert set(part.date) == set(pd.date_range(start, end))
        assert list(part[FIELDS].sum()) == EXPECTED[year]
        monthly = part.groupby(part.date.dt.month)[FIELDS].sum()
        monthly["days"] = part.groupby(part.date.dt.month).size()
        monthly = monthly.rename_axis("month").reset_index()
        monthly.insert(0, "year", year)
        frames.append(monthly)
    for start, end, expected in WINDOWS:
        part = d[d.date.between(start, end)]
        assert len(part) == 30 and list(part[FIELDS].sum()) == expected
    return pd.concat(frames, ignore_index=True)

def render(monthly):
    assert len(monthly) == 22
    totals = monthly.groupby("year")[FIELDS].sum()
    for year, expected in EXPECTED.items():
        assert list(totals.loc[year]) == expected
    print(totals)
    print("Change (%):", ((totals.loc[2026] / totals.loc[2025] - 1) * 100).round(1).to_dict())
    specs = [(FIELDS[0], 20, 5, "figure_2_air_sorties.png", 318),
             (FIELDS[1], 15, 5, "figure_3_median_line_crossings.png", 326),
             (FIELDS[2], 16, 4, "figure_4_vessel_detections.png", 300)]
    (ROOT / "figures").mkdir(exist_ok=True)
    for field, ymax, step, name, height in specs:
        fig, ax = plt.subplots(figsize=(1406/200, height/200), dpi=200)
        fig.patch.set_facecolor("#ffffff")
        ax.set_facecolor("#f5f7fa")
        for year, color in [(2025, "#215779"), (2026, "#b95038")]:
            a = monthly[monthly.year == year].sort_values("month")
            ax.plot(a.month, a[field] / a.days, color=color, marker="o",
                    linewidth=1.65, markersize=3.6, label=str(year))
        ax.set_ylim(0, ymax)
        ax.set_xlim(.65, 11.35)
        ax.set_xticks(range(1, 12), [calendar.month_abbr[i] for i in range(1, 11)] + ["Nov*"])
        ax.yaxis.set_major_locator(MultipleLocator(step))
        ax.set_ylabel("Daily mean", fontsize=9)
        ax.tick_params(labelsize=8.5, length=2.5, colors="#263746")
        ax.grid(axis="y", color="#d5dce5", linewidth=.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color("#667788")
            ax.spines[side].set_linewidth(.6)
        ax.legend(loc="upper right", bbox_to_anchor=(1, 1.26), ncol=2,
                  frameon=False, fontsize=8.5, borderaxespad=0)
        fig.subplots_adjust(left=.075, right=.99, top=.80, bottom=.17)
        fig.savefig(ROOT / "figures" / name, dpi=200)
        plt.close(fig)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=Path)
    args = parser.parse_args()
    out = ROOT / "data" / "monthly_aggregate.csv"
    if args.records:
        monthly = aggregate(args.records)
        out.parent.mkdir(exist_ok=True)
        monthly.to_csv(out, index=False)
        print("Both 30-day windows verified against the original daily file.")
    else:
        monthly = pd.read_csv(out)
    render(monthly)
