#!/usr/bin/env python3
"""fig_floor_correction.py -- fig 7: the all-order floor subtraction (a citable methods
contribution). LEFT: scale-mixture closure k_eff before (2nd-order baseline) vs after
(all-order <kappa_M(t_pla)>) -- the stochastic voronoi is pulled from ~2-3 to ~1 while the
periodic lattices barely move. RIGHT: the correction Delta is keyed to the floor-bias/signal
variable skew(t_pla)/Var(t_pla) (rho=0.80), NOT to skewness alone (rho=0.17) -- so it lands on
the small-signal/skewed-foam configs and ~0 on the clean ones. Reads e2_methods_lock.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

J = fs.load("e2_methods_lock.json")
rows = J["per_config"]
order = ["rectilinear", "schwarzp", "gyroid", "voronoi"]

fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.5))

# LEFT: before/after k_eff (theory = 1)
ax[0].axhline(1.0, color="0.4", lw=1.0)
ax[0].axhspan(0.92, 1.08, color="0.9", zorder=0)
for r in rows:
    c = fs.COLORS[r["topology"]]
    ax[0].plot([0, 1], [r["k_eff_2nd"], r["k_eff_all"]], "-", color=c, lw=1.0, alpha=0.5, zorder=2)
    ax[0].plot(0, r["k_eff_2nd"], "o", color=c, ms=6, mec="k", mew=0.3, zorder=3)
    ax[0].plot(1, r["k_eff_all"], "s", color=c, ms=6, mec="k", mew=0.3, zorder=3)
vmean2 = np.mean([r["k_eff_2nd"] for r in rows if r["topology"] == "voronoi"])
vmeanA = np.mean([r["k_eff_all"] for r in rows if r["topology"] == "voronoi"])
ax[0].annotate(f"voronoi\n{vmean2:.2f} $\\to$ {vmeanA:.2f}", xy=(0.5, 2.2), fontsize=8.5,
               color=fs.COLORS["voronoi"], ha="center", fontweight="bold")
ax[0].set_xticks([0, 1]); ax[0].set_xticklabels(["2nd-order\nbaseline", "all-order\nfloor"])
ax[0].set_xlim(-0.25, 1.25)
ax[0].set_ylabel(r"scale-mixture closure $k_\mathrm{eff}=\Delta\kappa_4/(3a_\mathrm{eff}^2\mathrm{Var}(t_\mathrm{pla}))$")
ax[0].set_title("all-order subtraction $\\to k_\\mathrm{eff}\\!\\approx\\!1$ for all families", fontsize=9.5)
from matplotlib.lines import Line2D
ax[0].legend(handles=[Line2D([], [], marker="o", ls="", color=fs.COLORS[t], label=t, mec="k", mew=0.3)
                      for t in order], fontsize=7.5, loc="upper right", title="topology")

# RIGHT: Delta keyed to floor-bias/signal (rho=0.80) not skewness alone
for t in order:
    xs = [r["key_var"] for r in rows if r["topology"] == t]
    ys = [r["delta"] for r in rows if r["topology"] == t]
    ax[1].scatter(xs, ys, c=fs.COLORS[t], s=55, edgecolor="k", linewidth=0.4, zorder=3, label=t)
ax[1].axhline(0, color="grey", lw=0.8, ls=":")
ax[1].set_xlabel(r"skew$(t_\mathrm{pla})/$Var$(t_\mathrm{pla})$  (floor-bias / signal)")
ax[1].set_ylabel(r"$\Delta = k_\mathrm{eff}^\mathrm{2nd} - k_\mathrm{eff}^\mathrm{all-order}$")
ax[1].set_title(rf"correction keyed to floor-bias/signal: $\rho={J['rho_delta_keyvar']:.2f}$"
                rf"  (vs $\rho={J['rho_delta_skew']:.2f}$ for skew alone)", fontsize=9)

fig.suptitle("All-order floor subtraction: stochastic-voronoi closure restored to 1, "
             "correction physically keyed (not over-fitting)", fontsize=9.5)
fig.tight_layout(rect=(0, 0, 1, 0.96))
fs.save(fig, "fig_floor_correction")
