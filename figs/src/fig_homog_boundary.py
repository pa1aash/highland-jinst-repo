#!/usr/bin/env python3
"""fig_homog_boundary.py -- fig 6 (fig:boundary): geometry excess kurtosis gamma2(cell) at
200 MeV, rectilinear + gyroid (transport), with the detector-foam + print band shaded on the
FAILING side, the full-Geant4 anchors at the printable 2.5 mm cell and the 0.2 mm foam-scale
cell, the sub-um c_homog crossing labelled transport-derived, AND the E5 MSC robustness of the
qualitative failure: the Geant4 foam-scale gamma2 under WentzelVI (1.97) vs Urban (0.90) -- both
>> the homogeneous gamma2 = 0. Reads homog_boundary.json, foam_spotcheck.json, e5_msc_systematic.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

H = fs.load("homog_boundary.json")
F = fs.load("foam_spotcheck.json")
E5 = fs.load("e5_msc_systematic.json")
P = 200
cols = {"rectilinear": fs.COLORS["rectilinear"], "gyroid": fs.COLORS["gyroid"]}

fig, ax = plt.subplots(figsize=(7.2, 5.0))
ax.axvspan(*fs.FOAM_BAND, color="#f2c14e", alpha=0.28, zorder=0)
ax.text(0.155, 0.12, "detector-foam\n+ print band", fontsize=8, ha="center", color="#7a5c00")
ax.axhline(0, color="0.6", lw=0.8, ls="-", zorder=1)

for name, c in cols.items():
    cur = H["gamma2_curves"][name][str(P)]
    cells = np.array(sorted(float(k) for k in cur))
    g2 = np.array([cur[f"{x:g}"] for x in cells])
    ax.plot(cells, g2, "-", color=c, lw=1.9, label=f"{name} (transport)")

# full-Geant4 anchors (200 MeV): printable 2.5 mm + foam-scale 0.2 mm (rect)
g4_rect_02 = F["by_topo"]["rectilinear"]["by_res"]["8"]["gamma2"]
anchors = {"rectilinear": {2.5: 2.19, 0.2: g4_rect_02}, "gyroid": {2.5: 1.16}}
for name, pts in anchors.items():
    for cell, g in pts.items():
        ax.plot(cell, g, "s", color=cols[name], ms=10, mec="k", mew=1.0, zorder=6)

# E5 MSC robustness at the 0.2 mm foam cell: WentzelVI 1.97 vs Urban 0.90 (both >> 0)
g_wvi = E5["foam"]["locked_gamma2_g4"]      # 1.965
g_urb = E5["foam"]["measured_gamma2_alt"]   # 0.904
ax.plot(0.2, g_urb, "D", color="#7a1f1f", ms=9, mec="k", mew=0.8, zorder=7)
ax.annotate("", xy=(0.2, g_urb), xytext=(0.2, g_wvi),
            arrowprops=dict(arrowstyle="<->", color="0.3", lw=1.0))
ax.text(0.235, 1.45, "MSC band\n(WentzelVI 1.97\n$\\to$ Urban 0.90;\nboth $\\gg$ 0)",
        fontsize=7.3, color="0.2")

ax.text(0.0065, 0.30, "homogeneous recovers\n($c_\\mathrm{homog}\\sim\\mu$m,\ntransport-derived,\noff-plot left)",
        fontsize=7.5, color="#1a5e1a", style="italic", ha="left")
ax.text(1.25, 2.34, "fails (resolves chords)", fontsize=8, color="#7a1f1f", style="italic")

ax.set_xscale("log")
ax.set_xlabel("cell size [mm]")
ax.set_ylabel(r"geometry excess kurtosis $\gamma_2 = \Delta\kappa_4/\kappa_2^2$")
ax.set_title("Homogeneous-shape boundary (200 MeV): foams fail ($\\gamma_2\\!\\approx\\!$max),\n"
             "recovery only at $\\sim\\mu$m; the qualitative failure is MSC-robust (Geant4, both lists)",
             fontsize=9)
ax.set_ylim(-0.15, 2.6)
hand = [Line2D([], [], color=cols["rectilinear"], lw=1.9, label="rectilinear (transport)"),
        Line2D([], [], color=cols["gyroid"], lw=1.9, label="gyroid (transport)"),
        Line2D([], [], color="k", marker="s", ls="", ms=9, label="full Geant4 (WentzelVI)"),
        Line2D([], [], color="#7a1f1f", marker="D", ls="", ms=8, label="Geant4 Urban (0.2 mm)")]
ax.legend(handles=hand, fontsize=8, loc="lower right")
fs.save(fig, "fig_homog_boundary")
