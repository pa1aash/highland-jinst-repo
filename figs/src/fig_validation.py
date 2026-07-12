#!/usr/bin/env python3
"""fig_validation.py -- engine + transport-tool validation, two panels.

(a) Solid-slab Highland validation: the tail-robust core-width residual
    (sigma_core/theta_0 - 1) vs control-slab thickness t, for 200/500/1000 MeV.
    A flat, few-percent, step-converged offset (not a t- or step-dependent
    artefact); the 16 mm headline points are annotated. Data: VALIDATION.md
    (committed; locked).
(b) Transport-aware Delta_kappa4 against full Geant4 on a y=x axis at the
    validation cells (rectilinear + gyroid; 2.5/1.0/0.5 mm; 200 MeV). Inset: the
    0.2 mm foam-scale rectilinear check on the floor-free wandering/straight
    chord-variance ratio (Geant4 0.854 vs transport 0.868).
Reads transport_vs_g4.json. Highland residuals and the 0.2 mm ratio are committed
values (VALIDATION.md / transport_vs_g4.md), hardcoded with provenance.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

TG = fs.load("transport_vs_g4.json")
RATIO_TA = 0.868       # transport prediction, 0.2 mm rect @200 MeV
RATIO_G4 = 0.854       # Geant4 (committed: gamma2 1.965 / straight 2.301)
RATIO_G4_ERR = 0.068 / 2.301
# SOURCE: data/analysis/transport_vs_g4.md (foam table, rect res8 row).

# Highland core-width residual (sigma_core/theta_0 - 1) [%] vs slab t [mm].
# SOURCE: VALIDATION.md section 1 (committed, locked).
HRES = {
    200:  ([3, 4, 8, 16], [-5.21, -5.14, -4.55, -3.07]),
    500:  ([3, 4, 8, 16], [-5.06, -4.87, -4.55, -3.65]),
    1000: ([3, 4, 8, 16], [-4.49, -4.28, -3.94, -3.31]),
}


def main():
    fig, (axA, axB) = plt.subplots(1, 2, figsize=(fs.FULL, fs.FULL * 0.46),
                                   width_ratios=[1.06, 0.94])

    # ================= (a) solid-slab Highland residual =================
    axA.axhline(0, color=fs.MUTE, lw=0.9, zorder=2)
    # annotate only the 16 mm VALUES (energy is the legend's job), spread with thin
    # leaders so the three close values do not collide with each other or the markers.
    val_y = {200: -2.65, 1000: -3.35, 500: -4.05}
    for E in (200, 500, 1000):
        t, r = HRES[E]
        t, r = np.array(t, float), np.array(r, float)
        axA.plot(t, r, "-", color=fs.HERO, lw=1.3, zorder=3)
        axA.plot(t, r, fs.MARKERS["rectilinear"], ms=5.5, mew=1.1, zorder=4,
                 **fs.estyle(E, fs.HERO))
        axA.annotate(rf"${r[-1]:.2f}\%$", xy=(16, r[-1]), xytext=(18.7, val_y[E]),
                     fontsize=8, color=fs.HERO, ha="left", va="center",
                     arrowprops=dict(arrowstyle="-", color=fs.MUTE, lw=0.6,
                                     shrinkA=2, shrinkB=3))
    axA.set_xscale("log")
    axA.set_xlim(2.4, 30)
    axA.set_ylim(-6.0, 0.7)
    axA.set_xticks([3, 4, 8, 16])
    axA.set_xticklabels(["3", "4", "8", "16"])
    from matplotlib.ticker import NullLocator
    axA.xaxis.set_minor_locator(NullLocator())
    axA.set_xlabel(r"control-slab thickness $t$ [mm]")
    axA.set_ylabel(r"core-width residual $\sigma_\mathrm{core}/\theta_0-1$ [\%]")
    # energy-fill key (one small legend in the empty lower-left)
    from matplotlib.lines import Line2D
    keys = [Line2D([], [], ls="none", marker="o", ms=5.5, mew=1.1,
                   label=rf"\SI{{{E}}}{{MeV}}", **fs.estyle(E, fs.HERO))
            for E in (200, 500, 1000)]
    # legend in the empty upper band (all residuals sit below -3%)
    axA.legend(handles=keys, loc="upper left", bbox_to_anchor=(0.02, 0.98),
               fontsize=8, handletextpad=0.4, labelspacing=0.3, borderaxespad=0.0)
    fs.despine(axA)
    fs.panel(axA, "a")

    # ================= (b) ray-tracer vs Geant4 (y=x) =================
    lim = [1.0, 5.25]
    axB.plot(lim, lim, "-", color=fs.MUTE, lw=1.0, zorder=2)
    axB.text(4.98, 5.06, r"$y=x$", color=fs.MUTE, fontsize=9, ha="center",
             va="center", rotation=45)
    lab = {("rectilinear", 0.5): (-13, 7), ("rectilinear", 1.0): (9, -12),
           ("rectilinear", 2.5): (13, 0), ("gyroid", 2.5): (13, 4),
           ("gyroid", 1.0): (13, -6), ("gyroid", 0.5): (-13, -9)}
    dodge = {("gyroid", 0.5): -0.07, ("gyroid", 1.0): 0.07}
    for r in TG:
        t, cell = r["name"], r["cell"]
        c = fs.COLORS[t]
        g4, lo, hi, ta = (r["dk4_g4"] * 1e10, r["dk4_g4_lo"] * 1e10,
                          r["dk4_g4_hi"] * 1e10, r["dk4_ta"] * 1e10)
        xpos = ta + dodge.get((t, cell), 0.0)
        axB.errorbar(xpos, g4, yerr=[[g4 - lo], [hi - g4]], fmt=fs.MARKERS[t], ms=6,
                     ecolor=c, elinewidth=0.9, capsize=2.2, capthick=0.8,
                     zorder=4, **fs.estyle(200, c))
        dx, dy = lab[(t, cell)]
        axB.annotate(rf"{cell:g}", (xpos, g4), textcoords="offset points",
                     xytext=(dx, dy), fontsize=8.5, color=c,
                     ha=("right" if dx < 0 else "left"), va="center", zorder=5,
                     arrowprops=dict(arrowstyle="-", color=c, lw=0.6, shrinkA=1,
                                     shrinkB=6))
    axB.text(3.78, 5.04, r"rectilinear", color=fs.COLORS["rectilinear"],
             fontsize=9.5, ha="center", va="center")
    axB.text(1.62, 2.62, r"gyroid", color=fs.COLORS["gyroid"], fontsize=9.5,
             ha="center", va="center")
    axB.set_xlim(*lim); axB.set_ylim(*lim)
    axB.set_xticks([1, 2, 3, 4, 5]); axB.set_yticks([1, 2, 3, 4, 5])
    axB.set_aspect("equal")
    axB.set_xlabel(r"transport-aware $\Delta\kappa_4$ [$10^{-10}\,\mathrm{rad}^4$]")
    axB.set_ylabel(r"Geant4 $\Delta\kappa_4$ [$10^{-10}\,\mathrm{rad}^4$]")
    fs.despine(axB)
    fs.panel(axB, "b")

    # ---- inset: 0.2 mm foam-scale chord-variance ratio (rect), upper-left ----
    # (the empty quadrant above y=x: its outside-frame tick labels and ylabel land
    # in data-free space instead of on the gyroid cell labels)
    axi = axB.inset_axes([0.19, 0.60, 0.36, 0.30])
    axi.axhline(RATIO_TA, color=fs.MUTE, lw=1.2, zorder=2)
    axi.text(0.94, RATIO_TA + 0.001, r"transport", fontsize=7.6, color=fs.MUTE,
             ha="right", va="bottom")
    axi.errorbar(0.4, RATIO_G4, yerr=RATIO_G4_ERR, fmt=fs.MARKERS["rectilinear"],
                 ms=6, ecolor=fs.COLORS["rectilinear"], elinewidth=0.9, capsize=2.2,
                 capthick=0.8, zorder=4, **fs.estyle(200, fs.COLORS["rectilinear"]))
    axi.text(0.4, RATIO_G4 - 0.011, r"Geant4", fontsize=7.6,
             color=fs.COLORS["rectilinear"], ha="center", va="top")
    axi.set_xlim(0, 1); axi.set_ylim(0.815, 0.895)
    axi.set_xticks([])
    axi.set_yticks([0.83, 0.86, 0.89]); axi.tick_params(labelsize=7.5, length=2.4)
    axi.set_ylabel(r"Var ratio", fontsize=8, labelpad=2)
    axi.set_title(r"\SI{0.2}{mm} foam", fontsize=7.8, pad=3)
    fs.despine(axi)

    fs.save(fig, "fig_validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
