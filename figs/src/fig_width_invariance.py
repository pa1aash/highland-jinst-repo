#!/usr/bin/env python3
"""fig_width_invariance.py -- Result 1: the width is geometry-blind. Clean, tight around 1.00;
topology-coloured points (fixed palette + marker), energy by fill, a soft +/-8% band, a thin
unity line. The message lives in the caption. Science unchanged. Reads e2_results_combined.json.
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

fig, ax = plt.subplots(figsize=(fs.SINGLE, fs.SINGLE * fs.GOLDEN))
ax.axhspan(0.92, 1.08, color=fs.FAINT, alpha=0.45, lw=0, zorder=0)
ax.axhline(1.0, color=fs.HERO, lw=0.8, zorder=1)

for r in rows:
    t = r["topology"]
    ax.plot(r["N_eff"], r["f_width"] / r["f_designed"], fs.MARKERS[t], ms=3.6,
            mfc=fs.COLORS[t] if r["E"] == 500 else "white", mec=fs.COLORS[t], mew=0.7,
            alpha=0.95, zorder=3)

ax.set_xscale("log")
ax.set_xlim(1.7, 22); ax.set_ylim(0.84, 1.16)
ax.set_xlabel(r"$N_\mathrm{eff}$")
ax.set_ylabel(r"$\kappa_2^\mathrm{struct}/\kappa_2^\mathrm{solid@}fL$")
ax.text(0.97, 0.10, r"$\pm 8\%$", transform=ax.transAxes, ha="right", fontsize=6.6, color=fs.MUTE)
fs.despine(ax)

hk = [Line2D([], [], marker=fs.MARKERS[t], ls="", mfc=fs.COLORS[t], mec=fs.COLORS[t],
             ms=3.4, label=fs.TOPO_LABEL[t]) for t in ("rectilinear", "schwarzp", "gyroid", "voronoi")]
ax.legend(handles=hk, loc="upper left", fontsize=6.2, ncol=2, handletextpad=0.3,
          columnspacing=1.0, labelspacing=0.2, borderaxespad=0.2)
fs.save(fig, "fig_width_invariance")
