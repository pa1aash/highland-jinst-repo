#!/usr/bin/env python3
"""fig_neff_collapse_campaign.py -- S6 E2: the N_eff collapse with CAMPAIGN data.

Plots Delta_kappa4 vs N_eff for all topologies from data/analysis/e2_results.json,
overlays the theory slope -1, marks diamond as the N_eff->inf consistency corner
(excluded from the fit), and annotates the fitted exponent. Replaces the S4
geometry/theory skeleton with measured Geant4 Delta_kappa4.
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
colors = {"rectilinear": "#d62728", "gyroid": "#1f77b4", "schwarzp": "#2ca02c",
          "diamond": "#9467bd", "voronoi": "#ff7f0e"}
markers = {200: "o", 500: "s", 1000: "^"}

fig, ax = plt.subplots(figsize=(7.2, 5.0))
for r in rows:
    if not (r["dk4"] > 0 and np.isfinite(r["N_eff"])):
        continue
    diamond = r["topology"] == "diamond"
    ax.errorbar(r["N_eff"], r["dk4"],
                yerr=[[max(r["dk4"]-r["dk4_lo"], 1e-30)], [max(r["dk4_hi"]-r["dk4"], 1e-30)]],
                fmt=markers.get(r["E"], "o"), ms=6, mfc="none" if diamond else colors[r["topology"]],
                mec=colors[r["topology"]], ecolor=colors[r["topology"]], alpha=0.55 if diamond else 0.9)

fit = J.get("exponent_fit")
if fit:
    xs = np.array([r["N_eff"] for r in rows if r["dk4"] > 0 and r["topology"] != "diamond"
                   and not r["thin"] and np.isfinite(r["N_eff"])])
    if xs.size:
        xx = np.array([xs.min(), xs.max()])
        ax.plot(xx, np.exp(fit["intercept"]) * xx ** fit["slope"], "k-", lw=1.5,
                label=f"fit slope = {fit['slope']:.2f} (theory $-1$), $R^2$={fit['r2']:.2f}")
        ax.plot(xx, np.exp(fit["intercept"]) * (xx/xx[0]) ** (-1.0) * xx[0]**fit["slope"],
                "k--", lw=1, alpha=0.5, label="slope $-1$ (theory)")

# legend proxies for topology
from matplotlib.lines import Line2D
leg = [Line2D([], [], marker="o", ls="", color=c, label=t) for t, c in colors.items()]
ax.add_artist(ax.legend(handles=leg, fontsize=7.5, loc="upper right", title="topology"))
if fit:
    ax.legend(fontsize=8, loc="lower left")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel(r"$N_\mathrm{eff} = f(1-f)L^2/\mathrm{Var}(t)$")
ax.set_ylabel(r"geometry-induced $\Delta\kappa_4$  [rad$^4$]")
ax.set_title("N_eff collapse (campaign Geant4 $\\Delta\\kappa_4$; diamond = $N_\\mathrm{eff}\\to\\infty$ corner, open)",
             fontsize=9)
ax.grid(True, which="both", alpha=0.25)
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_neff_collapse_campaign.pdf")
fig.savefig(out)
print("wrote", out)
