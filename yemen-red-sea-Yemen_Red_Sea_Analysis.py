"""Reproduce the figures and descriptive checks from the revised Yemen brief.

Usage: python Yemen_Red_Sea_Analysis.py ./inputs ./figures
Dependencies: pandas, matplotlib.
Inputs: original ACLED aggregated CSV, UCDP Candidate 26.01–26.09 CSV,
and diagnostico_global.zip (contains gdelt_reciente.csv).
The original diagnostic script filters GDELT event dates 15 Nov–5 Dec 2026
and excludes missing location country codes or GoldsteinScale. The ZIP is a
summary, not the raw GDELT records. Do not redistribute restricted raw data.
"""
import argparse
import csv
from pathlib import Path
from zipfile import ZipFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import StrMethodFormatter

# Simplified mainland outline: johan/world.geo.json, YEM.geo.json,
# blob de700bbfc6e4261f7c0a4bd6dd672d14f11ea12d. Socotra outline omitted.
# https://github.com/johan/world.geo.json/blob/master/countries/YEM.geo.json
BOUNDARY = [[53.108573, 16.651051], [52.385206, 16.382411], [52.191729, 15.938433], [52.168165, 15.59742], [51.172515, 15.17525], [49.574576, 14.708767], [48.679231, 14.003202], [48.238947, 13.94809], [47.938914, 14.007233], [47.354454, 13.59222], [46.717076, 13.399699], [45.877593, 13.347764], [45.62505, 13.290946], [45.406459, 13.026905], [45.144356, 12.953938], [44.989533, 12.699587], [44.494576, 12.721653], [44.175113, 12.58595], [43.482959, 12.6368], [43.222871, 13.22095], [43.251448, 13.767584], [43.087944, 14.06263], [42.892245, 14.802249], [42.604873, 15.213335], [42.805015, 15.261963], [42.702438, 15.718886], [42.823671, 15.911742], [42.779332, 16.347891], [43.218375, 16.66689], [43.115798, 17.08844], [43.380794, 17.579987], [43.791519, 17.319977], [44.062613, 17.410359], [45.216651, 17.433329], [45.399999, 17.333335], [46.366659, 17.233315], [46.749994, 17.283338], [47.000005, 16.949999], [47.466695, 17.116682], [48.183344, 18.166669], [49.116672, 18.616668], [52.00001, 19.000003], [52.782184, 17.349742], [53.108573, 16.651051]]

RED, TEAL, GRAY = "#ad5146", "#267c82", "#526575"
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":8,
    "axes.spines.top":False, "axes.spines.right":False,
    "axes.labelcolor":GRAY, "xtick.color":GRAY, "ytick.color":GRAY})

def main(inputs, out):
    out.mkdir(exist_ok=True, parents=True)
    lines = next(inputs.glob("ACLED*.csv")).read_text(encoding="utf-8-sig").splitlines()
    header = lines[0].rstrip(";").split(",")
    rows = [next(csv.reader([line.rstrip(";")[1:-1].replace('""','"').replace('";"',';')]))
            for line in lines[1:] if line.strip()]
    assert all(len(row)==len(header) for row in rows), "Unexpected ACLED export schema"
    a = pd.DataFrame(rows, columns=header)
    a["week"] = pd.to_datetime(a.week)
    a["events"] = pd.to_numeric(a.events)
    y = a[a.country.eq("Yemen") & a.event_type.isin(
        ["Battles","Explosions/Remote violence","Violence against civilians"]) &
        a.week.between("2026-01-03","2026-12-05")].copy()
    assert not y.duplicated().any(), "Identical aggregate rows found"
    w = y.groupby("week").events.sum().sort_index()
    # Analyst-selected descriptive cutoff, not an estimated change point.
    pre = w[w.index < "2026-08-01"]
    post = w[w.index >= "2026-08-01"]
    assert len(pre)==30 and len(post)==19
    print(f"ACLED: {y.events.sum():,} events; {len(y):,} aggregate rows")
    print(f"Jan–Jul: {pre.mean():.1f}/week ({len(pre)} weeks); Aug–Dec: {post.mean():.1f}/week ({len(post)} weeks); ratio {post.mean()/pre.mean():.1f}x")
    rank = y.groupby("admin1").events.sum().sort_values(ascending=False)
    print(f"Taizz: {100*rank.loc['Taizz']/y.events.sum():.1f}%")
    u = pd.read_csv(next(inputs.glob("GEDEvent*.csv")), low_memory=False)
    u = u[u.country.eq("Yemen (North Yemen)")].copy()
    u["date_start"] = pd.to_datetime(u.date_start)
    u = u[u.date_start.between("2026-01-01","2026-09-30")]
    print(f"UCDP unique Candidate IDs: {u.id.nunique():,}; start dates {u.date_start.min().date()}–{u.date_start.max().date()}")
    with ZipFile(inputs/"diagnostico_global.zip") as z:
        g = pd.read_csv(z.open("gdelt_reciente.csv"))
    gy = g[g.ActionGeo_CountryCode.eq("YM")].iloc[0]
    print(f"GDELT negative share: Yemen {100*gy.negativos/gy.total:.1f}% ({gy.total:,} records); global {100*g.negativos.sum()/g.total.sum():.1f}% ({g.total.sum():,} records)")
    w.to_csv(out/"weekly_violence.csv")
    rank.to_csv(out/"governorate_violence.csv")
    fig, ax = plt.subplots(figsize=(3.25,1.79), dpi=300)
    r = rank.head(7).sort_values()
    ax.barh(r.index,r.values,color=RED)
    ax.set_xlabel("Events"); ax.grid(axis="x",alpha=.17); ax.set_axisbelow(True)
    fig.tight_layout(pad=.35); fig.savefig(out/"governorates.png"); plt.close(fig)

    # Bubble area encodes all filtered events for each administrative centroid.
    pts = y.groupby("admin1").agg(events=("events","sum"),lat=("centroid_latitude","first"),lon=("centroid_longitude","first"))
    pts[["lat","lon"]] = pts[["lat","lon"]].apply(pd.to_numeric, errors="coerce")
    pts = pts.dropna()
    fig, ax = plt.subplots(figsize=(3.25,1.79), dpi=300)
    x, yy = zip(*BOUNDARY)
    ax.fill(x, yy, color="#e6e9e6", edgecolor="#88969d", linewidth=.65, zorder=1)
    ax.scatter(pts.lon,pts.lat,s=pts.events/pts.events.max()*180,c=RED,alpha=.70,
               linewidth=.25,edgecolors="#873b34",zorder=2)
    for name, offset in [("Taizz",(-13,13)),("Lahij",(12,-6)),("Suqutra",(-7,10))]:
        ax.annotate(name,(pts.loc[name,"lon"],pts.loc[name,"lat"]),fontsize=6.4,
                    xytext=offset,textcoords="offset points",color="#18334a",
                    ha="right" if name!="Lahij" else "left",
                    arrowprops={"arrowstyle":"-", "color":"#526575", "lw":.5},zorder=3)
    ax.set(xlim=(42.1,54.8),ylim=(12.0,19.45),xlabel="Longitude (E)",ylabel="Latitude (N)")
    ax.set_xticks([44,46,48,50,52,54]); ax.set_yticks([13,15,17,19])
    ax.set_aspect("equal", adjustable="box"); ax.grid(alpha=.15)
    ax.tick_params(labelsize=6.5); ax.xaxis.label.set_size(7); ax.yaxis.label.set_size(7)
    fig.tight_layout(pad=.35); fig.savefig(out/"centroids.png"); plt.close(fig)

    fig,ax=plt.subplots(figsize=(6.85,1.92),dpi=250)
    ax.plot(w.index,w.values,color=RED,lw=1.8); ax.set_ylim(0,620)
    ax.axvline(pd.Timestamp("2026-08-01"),color=GRAY,ls="--",lw=.8)
    ax.grid(axis="y",alpha=.2); ax.set_axisbelow(True)
    ax.set_yticks([0,200,400,600])
    fig.tight_layout(pad=.5); fig.savefig(out/"weekly.png"); plt.close(fig)

    # EIA historical table, updated 3 March 2026; units million b/d.
    period=["2020","2021","2022","2023","2024","H1 2025"]
    bab=[5.7,6,8,9.3,4.1,4.2]; cape=[7.9,7.2,6.1,6.2,9.3,9.1]
    print(f"EIA H1 2025 vs 2023: Bab el-Mandeb {(bab[-1]/bab[3]-1)*100:.1f}%; Cape {(cape[-1]/cape[3]-1)*100:+.1f}%")
    fig,ax=plt.subplots(figsize=(6.85,2.19),dpi=250)
    ax.plot(period,bab,"o-",color=RED,label="Bab el-Mandeb")
    ax.plot(period,cape,"o-",color=TEAL,label="Cape of Good Hope")
    ax.set_ylim(0,11); ax.set_ylabel("Million barrels/day"); ax.legend(frameon=False,loc="lower left")
    ax.grid(axis="y",alpha=.2); ax.yaxis.set_major_formatter(StrMethodFormatter("{x:.1f}"))
    fig.tight_layout(pad=.5); fig.savefig(out/"oil_routes.png"); plt.close(fig)

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    main(args.inputs,args.output)
