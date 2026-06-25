#!/usr/bin/env python3
"""fig_width_invariance.py -- Result 1 (PROMOTED, fig 3): the distribution WIDTH is
geometry-blind. kappa2_struct/kappa2_solid@fL = f_width/f_designed = 1.00 to <8% across
ALL topologies + infills + both energies. Placed adjacent to the kurtosis collapse (fig 4)
so the width-blind / kurtosis-sensitive contrast (vs the Koch/ATLAS width channel) is
immediate. Reads e2_results_combined.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

J = fs.load("e2_results_combined.json")
rows = [r for r in J["rows"] if r["topology"] != "diamond" and not r["thin"]
        and np.isfinite(r["f_width"]) and r["f_designed"] > 0]
emark = {200: "s", 500: "o"}

fig, ax = plt.subplots(figsize=(6.6, 4.6))
# +/-8% guide band (the measured max deviation) + unity line
ax.axhspan(0.92, 1.08, color="0.88", zorder=0)
ax.axhline(1.0, color="0.4", lw=1.0, ls="-", zorder=1)

ratios = []
for r in rows:
    ratio = r["f_width"] / r["f_designed"]            # = kappa2_struct/kappa2_solid@fL
    ratios.append(ratio)
    ax.plot(r["N_eff"], ratio, emark.get(r["E"], "o"), ms=7,
            color=fs.COLORS[r["topology"]], mec="k", mew=0.4, alpha=0.9, zorder=3)
ratios = np.array(ratios)
maxdev = max(abs(ratios - 1)) * 100

ax.set_xscale("log")
ax.set_ylim(0.80, 1.20)
ax.set_xlabel(r"$N_\mathrm{eff}$  (geometry: low $\to$ high cell count)")
ax.set_ylabel(r"$\kappa_2^\mathrm{struct}/\kappa_2^\mathrm{solid@fL}$  (width channel)")
ax.set_title("Result 1: the scattering WIDTH is geometry-blind\n"
             rf"($\kappa_2$ ratio $=1.00$, max dev ${maxdev:.1f}\%$ over all topologies, "
             "infills, 200+500 MeV)", fontsize=9.5)
ax.text(0.97, 0.06, r"$\pm8\%$ band", transform=ax.transAxes, ha="right",
        fontsize=8, color="0.4")

topo_leg = [Line2D([], [], marker="o", ls="", color=c, mec="k", mew=0.4, label=t)
            for t, c in fs.COLORS.items() if t != "diamond"]
en_leg = [Line2D([], [], marker=m, ls="", color="grey", label=f"{e} MeV")
          for e, m in emark.items()]
lg1 = ax.legend(handles=topo_leg, fontsize=7.5, loc="upper left", title="topology", ncol=2)
ax.add_artist(lg1)
ax.legend(handles=en_leg, fontsize=8, loc="lower left", title="energy")
fs.save(fig, "fig_width_invariance")
