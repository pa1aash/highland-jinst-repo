#!/usr/bin/env python3
"""fig_homog_boundary.py -- S6 Stage-2C: the homogeneous-approximation SHAPE boundary.
gamma2(cell) for rectilinear + gyroid at 200 MeV (transport tool), with the detector-foam
+ printable band shaded entirely on the FAILING side, c_break (line-integral boundary) and
c_homog (gamma2 -> 0.1 shape boundary) marked, and the full-Geant4 anchor points at the
2.5 mm printable cell and the 0.2 mm foam-scale cell. Reads data/analysis/homog_boundary.json
and data/analysis/foam_spotcheck.json.
"""
from __future__ import annotations
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
H = json.load(open(os.path.join(ROOT, "data", "analysis", "homog_boundary.json")))
F = json.load(open(os.path.join(ROOT, "data", "analysis", "foam_spotcheck.json")))
P = 200
colors = {"rectilinear": "#d62728", "gyroid": "#1f77b4"}

fig, ax = plt.subplots(figsize=(7.4, 5.0))
# foam + printable band: ~100-500 um pores (failing side)
ax.axvspan(0.1, 0.5, color="0.85", zorder=0)
ax.text(0.22, 0.05, "detector-foam\n+ print band", fontsize=8, ha="center", color="0.35")

for name, c in colors.items():
    cur = H["gamma2_curves"][name][str(P)]
    cells = np.array(sorted(float(k) for k in cur))
    g2 = np.array([cur[f"{x:g}"] for x in cells])
    ax.plot(cells, g2, "-", color=c, lw=1.8, label=f"{name} (transport)")
    cb = H["cell_break"][name][str(P)]
    if cb:
        ax.axvline(cb, color=c, ls=":", lw=1.0, alpha=0.7)

# Geant4 anchors: 2.5 mm (campaign) gamma2 ~ 2.2 rect / 1.2 gyroid; 0.2 mm foam (rect 1.97)
g4 = {"rectilinear": {2.5: 2.19, 0.2: F["by_topo"]["rectilinear"]["by_res"]["8"]["gamma2"]},
      "gyroid": {2.5: 1.16}}
for name, pts in g4.items():
    for cell, g in pts.items():
        ax.plot(cell, g, "s", color=colors[name], ms=9, mec="k", mew=0.8, zorder=5)
ax.plot([], [], "ks", ms=9, mec="k", label="full Geant4 (200 MeV)")

ax.annotate(r"$c_\mathrm{break}$" + "\n(line-integral)", xy=(0.27, 0.35),
            fontsize=8, color="0.3", ha="left")
ax.annotate(r"$c_\mathrm{homog}\sim\mu$m" + "\n($\\gamma_2\\to0$, shape)", xy=(0.006, 1.2),
            fontsize=8, color="0.3", ha="left")
ax.set_xscale("log")
ax.set_xlabel(r"cell size [mm]")
ax.set_ylabel(r"geometry excess kurtosis $\gamma_2$")
ax.set_title(r"Homogeneous-shape boundary at \SI{}{} 200 MeV: foams fail ($\gamma_2\!\approx\!$ max); "
             r"recovery only at $\sim\mu$m".replace("\\SI{}{} ", ""), fontsize=9)
ax.set_ylim(-0.1, 2.5)
ax.legend(fontsize=8, loc="center left")
ax.grid(True, which="both", alpha=0.2)
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_homog_boundary.pdf")
fig.savefig(out)
print("wrote", out)
