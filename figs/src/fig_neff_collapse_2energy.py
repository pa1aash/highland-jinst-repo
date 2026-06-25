#!/usr/bin/env python3
"""fig_neff_collapse_2energy.py -- MONEY FIGURE: the N_eff^-1 collapse.
Design (S8c): the DERIVED line is the hero (dark, solid, direct-labelled); OLS fit recessed;
WLS faint dashed + secondary; colour = topology (fixed), fill = energy (open 200 / filled 500),
shape = topology marker; diamond recessed; one subtle bracket per cluster for the
periodic-vs-stochastic dichotomy. Science unchanged. Reads e2_results_combined.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

J = fs.load("e2_results_combined.json")
rows = J["rows"]
aE = {int(k): v for k, v in J["a_eff_of_E"].items()}
L = 10.0


def Cval(r):
    return r["dk4"] / (3.0 * aE[r["E"]] ** 2 * r["f_built"] * (1 - r["f_built"]) * L ** 2)


fig, ax = plt.subplots(figsize=(fs.ONEHALF, fs.ONEHALF * fs.GOLDEN))

# --- data points: colour=topology, shape=topology marker, fill=energy ---
for r in rows:
    if not (r["dk4"] > 0 and np.isfinite(r["N_eff"])):
        continue
    C = Cval(r)
    Clo, Chi = r["dk4_lo"] / r["dk4"] * C, r["dk4_hi"] / r["dk4"] * C
    t = r["topology"]
    col = fs.COLORS[t]
    is_dia = t == "diamond"
    filled = r["E"] == 500
    ax.errorbar(r["N_eff"], C, yerr=[[max(C - Clo, 1e-30)], [max(Chi - C, 1e-30)]],
                fmt=fs.MARKERS[t], ms=3.6 if not is_dia else 3.0,
                mfc=(col if filled else "white") if not is_dia else "white",
                mec=col if not is_dia else fs.FAINT,
                ecolor=col if not is_dia else fs.FAINT,
                elinewidth=0.6, capsize=1.3, capthick=0.5,
                alpha=0.45 if is_dia else 0.95, zorder=2 if is_dia else 4)

xs = np.array([r["N_eff"] for r in rows if r["dk4"] > 0 and np.isfinite(r["N_eff"])])
xx = np.logspace(np.log10(xs.min() * 0.8), np.log10(xs.max() * 1.25), 80)

# --- WLS (faint, secondary) and OLS (recessed) ---
fit = J["exponent_fit"]
xf = np.array([xs.min() * 0.85, xs.max() * 1.2])
ax.plot(xf, np.exp(fit.get("intercept_wls", fit["intercept"])) * xf ** fit["slope_wls"],
        ls=(0, (4, 2)), color=fs.MUTE, lw=0.9, zorder=3)
ax.plot(xf, np.exp(fit["intercept"]) * xf ** fit["slope"], "-", color=fs.MUTE, lw=1.4, zorder=3)
# --- DERIVED line = HERO ---
ax.plot(xx, 1.0 / xx, "-", color=fs.HERO, lw=1.8, zorder=5)

# direct label on the hero line (single line, in the clear wedge above it; -21deg ~ visual
# slope of the -1 line at this axis aspect)
ax.text(2.0, 0.60, r"$C=N_\mathrm{eff}^{-1}$ \ (derived, no free parameter)",
        color=fs.HERO, fontsize=7, rotation=-21, rotation_mode="anchor", ha="left", va="bottom")
ax.text(0.975, 0.955, r"OLS $-0.98\,[-1.05,-0.91]$", transform=ax.transAxes, ha="right",
        fontsize=6.6, color=fs.MUTE)
ax.text(0.975, 0.895, r"WLS $-0.92$ (secondary)", transform=ax.transAxes, ha="right",
        fontsize=6.6, color=fs.MUTE)

ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel(r"$N_\mathrm{eff}=f(1-f)L^2/\mathrm{Var}(t)$")
ax.set_ylabel(r"$C=\Delta\kappa_4\,/\,[\,3a_\mathrm{eff}^2 f(1-f)L^2\,]$")
ax.set_xlim(1.7, 22); ax.set_ylim(0.018, 0.95)
fs.despine(ax)

# --- dichotomy: one short label per cluster, in whitespace, thin leaders ---
ax.annotate(r"\textbf{periodic:} cell-indep. $N_\mathrm{eff}$", xy=(2.3, 0.40),
            xytext=(2.2, 0.085), fontsize=6.6, color=fs.HERO, ha="left",
            arrowprops=dict(arrowstyle="-", color=fs.MUTE, lw=0.5, shrinkA=2, shrinkB=4))
ax.annotate(r"\textbf{stochastic:} $N_\mathrm{eff}\!\propto\!1/$cell", xy=(13, 0.10),
            xytext=(7.4, 0.43), fontsize=6.6, color=fs.COLORS["voronoi"], ha="left",
            arrowprops=dict(arrowstyle="-", color=fs.MUTE, lw=0.5, shrinkA=2, shrinkB=4))

# compact topology+energy key, in the empty upper-right wedge (below the fit text)
from matplotlib.lines import Line2D
hk = [Line2D([], [], marker=fs.MARKERS[t], ls="", mfc=fs.COLORS[t], mec=fs.COLORS[t],
             ms=3.4, label=fs.TOPO_LABEL[t]) for t in
      ("rectilinear", "schwarzp", "gyroid", "voronoi", "diamond")]
hk += [Line2D([], [], marker="o", ls="", mfc="white", mec=fs.HERO, ms=3.4, label=r"\SI{200}{MeV}"),
       Line2D([], [], marker="o", ls="", mfc=fs.HERO, mec=fs.HERO, ms=3.4, label=r"\SI{500}{MeV}")]
ax.legend(handles=hk, loc="upper right", bbox_to_anchor=(0.995, 0.84), fontsize=6.1,
          ncol=1, handletextpad=0.4, labelspacing=0.22, borderaxespad=0.0)
fs.save(fig, "fig_neff_collapse_2energy")
