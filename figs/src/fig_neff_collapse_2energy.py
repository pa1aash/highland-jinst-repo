#!/usr/bin/env python3
"""fig_neff_collapse_2energy.py -- S6 Stage-2B: the N_eff collapse at TWO energies
(200 + 500 MeV) on one axis -- the energy-universality figure. Each config's collapse
variable C = Delta_kappa4 / (3 a_eff(E)^2 f(1-f) L^2) folds out the energy-dependent
scattering power, so 200 and 500 MeV points should fall on the SAME parameter-free line
C = 1/N_eff. Marker shape = energy; colour = topology. Reads e2_results_combined.json.
"""
from __future__ import annotations
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
J = json.load(open(os.path.join(ROOT, "data", "analysis", "e2_results_combined.json")))
rows = J["rows"]
aE = {int(k): v for k, v in J["a_eff_of_E"].items()}
L = 10.0
colors = {"rectilinear": "#d62728", "schwarzp": "#2ca02c", "gyroid": "#1f77b4",
          "diamond": "#9467bd", "voronoi": "#ff7f0e"}
emark = {200: "s", 500: "o"}


def Cval(r):
    return r["dk4"] / (3.0 * aE[r["E"]] ** 2 * r["f_built"] * (1 - r["f_built"]) * L ** 2)


fig, ax = plt.subplots(figsize=(7.4, 5.2))
for r in rows:
    if not (r["dk4"] > 0 and np.isfinite(r["N_eff"])):
        continue
    C = Cval(r); Clo = r["dk4_lo"] / r["dk4"] * C; Chi = r["dk4_hi"] / r["dk4"] * C
    faint = r["topology"] == "diamond" or r["thin"]
    ax.errorbar(r["N_eff"], C, yerr=[[max(C - Clo, 1e-30)], [max(Chi - C, 1e-30)]],
                fmt=emark.get(r["E"], "o"), ms=6,
                mfc="none" if faint else colors[r["topology"]],
                mec=colors[r["topology"]], ecolor=colors[r["topology"]],
                alpha=0.4 if faint else 0.9)

xs = np.array([r["N_eff"] for r in rows if r["dk4"] > 0 and np.isfinite(r["N_eff"])])
xx = np.logspace(np.log10(xs.min() * 0.8), np.log10(xs.max() * 1.2), 50)
ax.plot(xx, 1.0 / xx, "k--", lw=1.2, label=r"theory  $C = N_\mathrm{eff}^{-1}$ (no free param)")
fit = J.get("exponent_fit")
if fit:
    xf = np.array([xs.min(), xs.max()])
    ax.plot(xf, np.exp(fit["intercept"]) * xf ** fit["slope"], "k-", lw=1.6,
            label=(f"combined OLS slope = {fit['slope']:.2f} "
                   f"[{fit['slope_lo']:.2f}, {fit['slope_hi']:.2f}]"))

topo_leg = [Line2D([], [], marker="o", ls="", color=c, label=t) for t, c in colors.items()]
en_leg = [Line2D([], [], marker=m, ls="", color="grey", label=f"{e} MeV") for e, m in emark.items()]
ax.add_artist(ax.legend(handles=topo_leg, fontsize=7.5, loc="upper right", title="topology"))
ax.add_artist(ax.legend(handles=en_leg, fontsize=8, loc="center right", title="energy"))
ax.legend(fontsize=8, loc="lower left")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel(r"$N_\mathrm{eff} = f(1-f)L^2/\mathrm{Var}(t)$  (as-built geometry)")
ax.set_ylabel(r"$C = \Delta\kappa_4\,/\,[3 a_\mathrm{eff}^2 f(1-f)L^2]$")
ax.set_title("N_eff collapse, energy-universality (200 + 500 MeV campaign $\\Delta\\kappa_4$)",
             fontsize=10)
ax.grid(True, which="both", alpha=0.25)
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_neff_collapse_2energy.pdf")
fig.savefig(out)
print("wrote", out)
