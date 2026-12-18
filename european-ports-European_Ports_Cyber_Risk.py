"""Reproduce the European ports cyber-disruption scenario study.

Usage: python European_Ports_Cyber_Risk.py --output figures
Requires NumPy and Matplotlib. No credentials or external input files needed.
Traffic baseline: HHLA Annual Report 2024, Economic environment — Sector.
https://report.hhla.de/annual-report-2024/management-report/economic-report/economic-environment/sector.html
All other model assumptions are hypothetical, not calibrated incident data.
"""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
import numpy as np

PORTS = {"Rotterdam": 13.8e6, "Antwerp-Bruges": 13.5e6, "Hamburg": 7.8e6}
N, SEED, DAYS = 100_000, 42, 366
NAVY, LIGHT, LOW, HIGH = "#2d4679", "#91b8ca", "#467b92", "#b56845"

def model(daily, duration, loss, recovery, unit_cost):
    backlog = daily * duration * loss
    recovery_days = backlog / (daily * recovery)
    cost_m = backlog * (duration + recovery_days) * unit_cost / 2 / 1e6
    return backlog, recovery_days, cost_m

def run(out):
    out.mkdir(parents=True, exist_ok=True)
    # Independent distributions within each scenario. The same 100,000
    # hypothetical scenarios are applied to all ports for fair comparison.
    rng = np.random.default_rng(SEED)
    duration = rng.triangular(2, 3, 7, N)
    loss = rng.uniform(.20, .80, N)
    recovery = rng.uniform(.10, .30, N)
    unit_cost = rng.uniform(20, 60, N)
    rows = []
    for name, annual in PORTS.items():
        backlog, recovery_days, cost_m = model(annual / DAYS, duration, loss, recovery, unit_cost)
        p05, median, p95 = np.percentile(cost_m, [5, 50, 95])
        rows.append([name, backlog.mean(), np.percentile(backlog, 95),
                     cost_m.mean(), median, p05, p95,
                     *np.percentile(recovery_days, [50, 95])])
        print(f"{name}: mean cost €{cost_m.mean():.1f}m; median €{median:.1f}m; "
              f"central 90% €{p05:.1f}–{p95:.1f}m; recovery P50/P95 "
              f"{np.percentile(recovery_days,50):.1f}/{np.percentile(recovery_days,95):.1f} days")
    expected = [[26.3,18.2,3.7,77.0],[25.8,17.8,3.6,75.3],[14.9,10.3,2.1,43.5]]
    assert np.allclose(np.round([r[3:7] for r in rows],1), expected)
    with (out/"simulation_summary.csv").open("w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["port","mean_backlog_teu","p95_backlog_teu","mean_cost_eur_m","median_cost_eur_m","p05_cost_eur_m","p95_cost_eur_m","median_recovery_days","p95_recovery_days"])
        w.writerows(rows)

    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,
        "axes.spines.top":False,"axes.spines.right":False,
        "axes.labelcolor":"#24364c","xtick.color":"#24364c","ytick.color":"#24364c"})
    fig,ax=plt.subplots(figsize=(6.35,2.309),dpi=300)
    x=np.arange(len(rows)); width=.32
    ax.bar(x-width/2,[r[1] for r in rows],width,color=NAVY,label="Mean")
    ax.bar(x+width/2,[r[2] for r in rows],width,color=LIGHT,label="95th percentile (exceeded in 5% of simulations)")
    ax.set_xticks(x,[r[0] for r in rows]); ax.set_ylabel("Cargo units (TEUs)")
    ax.set_ylim(0,180000); ax.set_yticks([0,50000,100000,150000])
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.legend(loc="upper right",frameon=False,fontsize=7.5)
    ax.grid(axis="y",alpha=.14); ax.set_axisbelow(True)
    fig.tight_layout(pad=.5); fig.savefig(out/"cargo_backlog.png"); plt.close(fig)

    base=[4,.5,.2,40]; daily=PORTS["Rotterdam"]/DAYS
    base_cost=model(daily,*base)[2]
    factors=[("Outage duration",0,(2,7)),("Capacity lost",1,(.2,.8)),
             ("Daily cost",3,(20,60)),("Recovery capacity",2,(.1,.3))]
    vals=[]
    for label,i,limits in factors:
        costs=[]
        for value in limits:
            varied=base.copy(); varied[i]=value
            costs.append(model(daily,*varied)[2])
        lo,hi=sorted(costs); vals.append((label,lo,hi,hi-lo))
    vals.sort(key=lambda r:r[3], reverse=True)
    with (out/"sensitivity_summary.csv").open("w",newline="") as f:
        w=csv.writer(f); w.writerow(["factor","low_cost_eur_m","high_cost_eur_m","range_eur_m"]); w.writerows(vals)
    print(f"Base case: €{base_cost:.1f}m")
    for name,lo,hi,span in vals: print(f"{name}: €{lo:.1f}–{hi:.1f}m (range €{span:.1f}m)")
    fig,ax=plt.subplots(figsize=(6.3,1.935),dpi=300)
    pos=np.arange(len(vals))
    for j,(name,lo,hi,span) in enumerate(vals):
        ax.barh(j,base_cost-lo,left=lo,color=LOW,height=.55)
        ax.barh(j,hi-base_cost,left=base_cost,color=HIGH,height=.55)
        ax.text(lo-.75,j,f"{lo:.1f}",ha="right",va="center",fontsize=8,color="#24364c")
        ax.text(hi+.75,j,f"{hi:.1f}",ha="left",va="center",fontsize=8,color="#24364c")
    ax.axvline(base_cost,color="#24364c",lw=1)
    ax.set_yticks(pos,[r[0] for r in vals]); ax.invert_yaxis()
    ax.set_xlim(0,72); ax.set_xticks(np.arange(0,71,10)); ax.set_xlabel("€ millions")
    ax.grid(axis="x",alpha=.12); ax.set_axisbelow(True)
    fig.tight_layout(pad=.45); fig.savefig(out/"cost_sensitivity.png"); plt.close(fig)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("figures"))
    run(parser.parse_args().output)
