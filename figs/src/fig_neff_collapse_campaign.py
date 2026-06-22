#!/usr/bin/env python3
"""fig_neff_collapse_campaign.py -- S6 E2: the N_eff collapse with CAMPAIGN data.

The collapse variable folds out the known (a, f, L) prefactor:
    C = Delta_kappa4_geom / (3 a^2 f(1-f) L^2)   ->  theory  C = 1/N_eff.
All topologies/infills should collapse onto the single parameter-free line C = 1/N_eff
(log-log slope -1, intercept 0). Diamond is the N_eff->inf consistency corner (open,
excluded from the fit); thin/unstable configs are drawn faint and excluded.
Reads data/analysis/e2_results.json (written by analysis/e2_analysis.py).
"""
from __future__ import annotations
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
J = json.load(open(os.path.join(ROOT, "data", "analysis", "e2_results.json")))
rows = J["rows"]
aE = {int(k): v for k, v in J.get("a_eff_of_E", J["a_of_E"]).items()}  # effective a (k~1)
L = 10.0
colors = {"rectilinear": "#d62728", "gyroid": "#1f77b4", "schwarzp": "#2ca02c",
          "diamond": "#9467bd", "voronoi": "#ff7f0e"}


def Cval(r):
    a = aE[r["E"]]; f = r["f_built"]
    return r["dk4"] / (3.0 * a ** 2 * f * (1 - f) * L ** 2)


fig, ax = plt.subplots(figsize=(7.2, 5.0))
for r in rows:
    if not (r["dk4"] > 0 and np.isfinite(r["N_eff"])):
        continue
    C = Cval(r); Clo = r["dk4_lo"] / r["dk4"] * C; Chi = r["dk4_hi"] / r["dk4"] * C
    diamond = r["topology"] == "diamond"
    faint = diamond or r["thin"]
    ax.errorbar(r["N_eff"], C,
                yerr=[[max(C - Clo, 1e-30)], [max(Chi - C, 1e-30)]],
                fmt="o", ms=6, mfc="none" if faint else colors[r["topology"]],
                mec=colors[r["topology"]], ecolor=colors[r["topology"]],
                alpha=0.4 if faint else 0.9)

# parameter-free theory line C = 1/N_eff
xs = np.array([r["N_eff"] for r in rows if r["dk4"] > 0 and np.isfinite(r["N_eff"])])
if xs.size:
    xx = np.logspace(np.log10(xs.min() * 0.8), np.log10(xs.max() * 1.2), 50)
    ax.plot(xx, 1.0 / xx, "k--", lw=1.2, label=r"theory  $C = N_\mathrm{eff}^{-1}$ (no free param)")

fit = J.get("exponent_fit")
if fit:
    xf = np.array([xs.min(), xs.max()])
    ax.plot(xf, np.exp(fit["intercept"]) * xf ** fit["slope"], "k-", lw=1.6,
            label=(f"fit slope = {fit['slope']:.2f} "
                   f"[{fit['slope_lo']:.2f}, {fit['slope_hi']:.2f}] (theory $-1$)"))

from matplotlib.lines import Line2D
leg = [Line2D([], [], marker="o", ls="", color=c, label=t) for t, c in colors.items()]
ax.add_artist(ax.legend(handles=leg, fontsize=7.5, loc="upper right", title="topology"))
ax.legend(fontsize=8, loc="lower left")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel(r"$N_\mathrm{eff} = f(1-f)L^2/\mathrm{Var}(t)$  (as-built geometry)")
ax.set_ylabel(r"$C = \Delta\kappa_4^\mathrm{geom}\,/\,[3a^2 f(1-f)L^2]$")
ax.set_title(f"N_eff collapse ({J.get('stage','')} campaign $\\Delta\\kappa_4$; "
             "diamond = $N_\\mathrm{eff}\\to\\infty$ corner, open)", fontsize=9)
ax.grid(True, which="both", alpha=0.25)
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_neff_collapse_campaign.pdf")
fig.savefig(out)
print("wrote", out)
