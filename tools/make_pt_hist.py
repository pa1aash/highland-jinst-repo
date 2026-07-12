#!/usr/bin/env python3
"""make_pt_hist.py -- derive the small, git-trackable input for the p(t) figure
(fig_pt) from the seeded P7 campaign runs: the beam-direction material line-integral
distribution p(t) for rectilinear, gyroid, and Voronoi at f = 0.40, 200 MeV, plus
the void-channel mass P(t = 0), the realised mean and variance, and the run's seed
from RUNLOG.csv. Output: data/analysis/pt_hist.json.

The kink figure is not touched: this artifact backs the geometry figure only. The
distributions are pure geometry probes (the tpla branch), independent of the
scattering physics.
"""
from __future__ import annotations
import csv, json, os
import numpy as np
import uproot

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = {t: os.path.join(ROOT, "data", "runs", f"camp_{t}_f40_E200.root")
        for t in ("rectilinear", "gyroid", "voronoi")}
OUT = os.path.join(ROOT, "data", "analysis", "pt_hist.json")

# seeds from RUNLOG (campaign_id P7_repro rows)
seeds = {}
with open(os.path.join(ROOT, "RUNLOG.csv")) as fh:
    for row in csv.reader(fh):
        if len(row) > 4 and row[0] == "P7_repro" and row[1].endswith("_f40_E200"):
            seeds[row[1]] = int(row[3])

BINS = np.linspace(0.0, 10.0, 101)      # 0.1 mm bins over the full depth L = 10 mm
out = {"bins_mm": BINS.tolist(), "E_MeV": 200, "f_designed": 0.40, "L_mm": 10.0,
       "topologies": {}}
for t, path in RUNS.items():
    tpla = uproot.open(path)["kinks"]["tpla"].array(library="np")
    h, _ = np.histogram(tpla, bins=BINS, density=True)
    out["topologies"][t] = {
        "density": h.tolist(),
        "p_void": float(np.mean(tpla == 0.0)),
        "mean_t_mm": float(tpla.mean()),
        "var_t_mm2": float(tpla.var()),
        "n": int(tpla.size),
        "run": os.path.relpath(path, ROOT),
        "seed": seeds.get(f"camp_{t}_f40_E200"),
    }
    print(f"{t:12s} n={tpla.size:.3g}  <t>={tpla.mean():.3f} mm  "
          f"Var(t)={tpla.var():.3f} mm^2  P(t=0)={np.mean(tpla == 0.0):.4f}")

# realised-mean check for the width-invariance residuals (referee point): for every
# available campaign run, the as-built mean line-integral relative to nominal fL.
# The kappa2 width ratio tracks <t>_realised/(fL); the Fig-3 spread is as-built fill,
# not a width-law violation.
import glob
out["mean_t_over_fL"] = {}
for path in sorted(glob.glob(os.path.join(ROOT, "data", "runs", "camp_*_E*.root"))):
    tag = os.path.basename(path)[:-5]
    try:
        f_nom = int(tag.split("_f")[1].split("_")[0]) / 100.0
        tpla = uproot.open(path)["kinks"]["tpla"].array(library="np")
        out["mean_t_over_fL"][tag] = round(float(tpla.mean() / (f_nom * 10.0)), 5)
    except Exception as e:            # unreadable/partial file: skip, never fail
        print("skip", tag, e)

json.dump(out, open(OUT, "w"))
print("wrote", OUT, f"({len(out['mean_t_over_fL'])} mean-t entries)")
