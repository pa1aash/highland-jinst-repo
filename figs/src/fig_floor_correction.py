#!/usr/bin/env python3
"""fig_floor_correction.py -- the all-order floor subtraction (methods). (a) closure k_eff
before (2nd-order) vs after (all-order): the stochastic Voronoi is restored ~2.05 -> 0.96 while
the periodic lattices barely move. (b) the correction Delta is keyed to floor-bias/signal
(rho=0.80), not skewness alone (rho=0.17). Science unchanged. Reads e2_methods_lock.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

J = fs.load("e2_methods_lock.json")
rows = J["per_config"]
order = ["rectilinear", "schwarzp", "gyroid", "voronoi"]

fig, ax = plt.subplots(1, 2, figsize=(fs.DOUBLE, fs.DOUBLE * 0.40))

# (a) before/after k_eff
ax[0].axhspan(0.92, 1.08, color=fs.FAINT, alpha=0.4, lw=0)
ax[0].axhline(1.0, color=fs.HERO, lw=0.7)
for r in rows:
    c = fs.COLORS[r["topology"]]
    ax[0].plot([0, 1], [r["k_eff_2nd"], r["k_eff_all"]], "-", color=c, lw=0.7, alpha=0.55, zorder=2)
    ax[0].plot(0, r["k_eff_2nd"], fs.MARKERS[r["topology"]], color=c, ms=3.4, mec="white", mew=0.4, zorder=3)
    ax[0].plot(1, r["k_eff_all"], fs.MARKERS[r["topology"]], color=c, ms=3.4, mec="white", mew=0.4, zorder=3)
v2 = np.mean([r["k_eff_2nd"] for r in rows if r["topology"] == "voronoi"])
vA = np.mean([r["k_eff_all"] for r in rows if r["topology"] == "voronoi"])
ax[0].annotate(rf"Voronoi ${v2:.2f}\!\to\!{vA:.2f}$", xy=(0.5, 2.3), fontsize=6.6,
               color=fs.COLORS["voronoi"], ha="center")
ax[0].set_xticks([0, 1]); ax[0].set_xticklabels(["2nd-order", "all-order"])
ax[0].set_xlim(-0.25, 1.25); ax[0].set_ylim(0.5, 3.4)
ax[0].set_ylabel(r"closure $k_\mathrm{eff}$")
fs.despine(ax[0]); fs.panel(ax[0], "a")
ax[0].legend(handles=[Line2D([], [], marker=fs.MARKERS[t], ls="", mfc=fs.COLORS[t], mec=fs.COLORS[t],
             ms=3.4, label=fs.TOPO_LABEL[t]) for t in order], loc="upper right", fontsize=6.0,
             labelspacing=0.2, handletextpad=0.3)

# (b) Delta keyed to floor-bias/signal
for t in order:
    xs = [r["key_var"] for r in rows if r["topology"] == t]
    ys = [r["delta"] for r in rows if r["topology"] == t]
    ax[1].plot(xs, ys, fs.MARKERS[t], color=fs.COLORS[t], ms=3.6, mec="white", mew=0.4, zorder=3)
ax[1].axhline(0, color=fs.MUTE, lw=0.6, ls=":")
ax[1].set_xlabel(r"$\mathrm{skew}(t_\mathrm{pla})/\mathrm{Var}(t_\mathrm{pla})$")
ax[1].set_ylabel(r"$\Delta = k_\mathrm{eff}^\mathrm{2nd}-k_\mathrm{eff}^\mathrm{all}$")
ax[1].text(0.96, 0.10, rf"$\rho={J['rho_delta_keyvar']:.2f}$ (vs $\rho={J['rho_delta_skew']:.2f}$ skew alone)",
           transform=ax[1].transAxes, ha="right", fontsize=6.4, color=fs.MUTE)
fs.despine(ax[1]); fs.panel(ax[1], "b")
fs.save(fig, "fig_floor_correction")
