#!/usr/bin/env python3
"""fig_validation.py -- engine + transport-tool validation. (a) Highland width offsets as
annotated points about a zero reference; (b) transport-aware Delta_kappa4 vs full Geant4 on a
y=x axis (clean markers + CI caps), with the 0.2 mm foam-scale in-band point direct-labelled.
Science unchanged. Reads transport_vs_g4.json + foam_spotcheck.json; Highland residuals locked S3.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

TG = fs.load("transport_vs_g4.json")
FO = fs.load("foam_spotcheck.json")
hi = {200: -3.07, 500: -3.65, 1000: -3.31}

fig, ax = plt.subplots(1, 2, figsize=(fs.DOUBLE, fs.DOUBLE * 0.40))

# (a) Highland offsets -- annotated points, zero reference
es = sorted(hi)
ax[0].axhline(0, color=fs.MUTE, lw=0.7)
ax[0].axhspan(-5, 0, color=fs.FAINT, alpha=0.30, lw=0)
for i, e in enumerate(es):
    ax[0].plot(i, hi[e], "o", color=fs.HERO, ms=4.5, zorder=3)
    ax[0].annotate(rf"${hi[e]:.2f}\%$", (i, hi[e]), textcoords="offset points",
                   xytext=(0, -9), ha="center", fontsize=6.6, color=fs.HERO)
ax[0].set_xticks(range(len(es))); ax[0].set_xticklabels([rf"\SI{{{e}}}{{MeV}}" for e in es])
ax[0].set_xlim(-0.5, len(es) - 0.5); ax[0].set_ylim(-5, 0.8)
ax[0].set_ylabel(r"$\sigma_\mathrm{core}/\theta_0 - 1$  (\SI{16}{mm})")
fs.despine(ax[0]); fs.panel(ax[0], "a")

# (b) transport vs Geant4, y=x
mk = {"rectilinear": fs.MARKERS["rectilinear"], "gyroid": fs.MARKERS["gyroid"]}
for r in TG:
    t = r["name"]; c = fs.COLORS[t]
    g4, lo, hi2, ta = r["dk4_g4"] * 1e10, r["dk4_g4_lo"] * 1e10, r["dk4_g4_hi"] * 1e10, r["dk4_ta"] * 1e10
    ax[1].errorbar(ta, g4, yerr=[[g4 - lo], [hi2 - g4]], fmt=mk[t], color=c, ms=4.2,
                   ecolor=c, elinewidth=0.6, capsize=1.6, capthick=0.5, mec="white", mew=0.5, zorder=4)
lim = [1.5, 5.0]
ax[1].plot(lim, lim, "-", color=fs.MUTE, lw=0.8, zorder=2)
ax[1].text(4.7, 4.55, r"$y=x$", color=fs.MUTE, fontsize=6.6, ha="right", rotation=37)
ax[1].set_xlim(*lim); ax[1].set_ylim(*lim)
ax[1].set_aspect("equal")
ax[1].set_xlabel(r"transport-aware $\Delta\kappa_4$ [$10^{-10}\,\mathrm{rad}^4$]")
ax[1].set_ylabel(r"Geant4 $\Delta\kappa_4$ [$10^{-10}\,\mathrm{rad}^4$]")
fr = FO["by_topo"]["rectilinear"]["by_res"]["8"]
ax[1].text(0.04, 0.96, r"\SI{0.2}{mm} foam (in-band):" + "\n"
           rf"break ratio ${fr['gamma2']/fr['gamma2_straight']:.3f}$ vs $0.868$",
           transform=ax[1].transAxes, va="top", fontsize=6.0, color="#7a2a22")
fs.despine(ax[1]); fs.panel(ax[1], "b")
ax[1].legend(handles=[Line2D([], [], marker=fs.MARKERS[t], ls="", mfc=fs.COLORS[t], mec=fs.COLORS[t],
             ms=4, label=fs.TOPO_LABEL[t]) for t in ("rectilinear", "gyroid")],
             loc="lower right", fontsize=6.2)
fs.save(fig, "fig_validation")
