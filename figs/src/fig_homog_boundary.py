#!/usr/bin/env python3
"""fig_homog_boundary.py -- the geometry excess kurtosis gamma2(cell) at 200 MeV (rect+gyroid,
transport), foam band shaded, full-Geant4 anchors at 2.5 mm + 0.2 mm, and the MSC robustness of
the qualitative failure shown as paired WentzelVI/Urban markers at the 0.2 mm foam cell (both
>> homogeneous gamma2 = 0). Restrained; prose -> caption. Reads homog_boundary.json,
foam_spotcheck.json, e5_msc_systematic.json.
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

fig, ax = plt.subplots(figsize=(fs.SINGLE, fs.SINGLE * fs.GOLDEN))
ax.axvspan(*fs.FOAM_BAND, color=fs.FOAM, alpha=0.55, lw=0, zorder=0)
ax.axhline(0, color=fs.MUTE, lw=0.6, zorder=1)

for t in ("rectilinear", "gyroid"):
    cur = H["gamma2_curves"][t][str(P)]
    cells = np.array(sorted(float(k) for k in cur))
    ax.plot(cells, [cur[f"{x:g}"] for x in cells], "-", color=fs.COLORS[t], lw=1.4, zorder=3)

# full-Geant4 anchors (WentzelVI): 2.5 mm both, 0.2 mm rect
g4 = {"rectilinear": {2.5: 2.19, 0.2: F["by_topo"]["rectilinear"]["by_res"]["8"]["gamma2"]},
      "gyroid": {2.5: 1.16}}
for t, pts in g4.items():
    for cell, g in pts.items():
        ax.plot(cell, g, fs.MARKERS[t], color=fs.COLORS[t], ms=5.0, mec="white", mew=0.6, zorder=5)

# MSC band at the 0.2 mm foam cell: WentzelVI vs Urban (both >> 0), as paired markers + connector
g_w, g_u = E5["foam"]["locked_gamma2_g4"], E5["foam"]["measured_gamma2_alt"]
ax.plot([0.2, 0.2], [g_u, g_w], "-", color=fs.MUTE, lw=0.7, zorder=4)
ax.plot(0.2, g_u, "D", color=fs.PHYS["Urban"], ms=4.2, mec="white", mew=0.5, zorder=6)
ax.text(0.235, 1.35, r"MSC band:" + "\n" + r"WVI $1.97\!\to\!$ Urban $0.90$",
        fontsize=6.0, color=fs.MUTE, va="center")

ax.text(0.011, 0.30, "homogeneous\nrecovers ($\\sim\\mu$m)", fontsize=6.4, color="#2a5a3a", va="center")
ax.text(1.15, 2.35, "fails", fontsize=6.6, color="#7a2a22", ha="center")
ax.text(0.13, -0.06, "foam / print", fontsize=6.2, color=fs.FOAM_EDGE, ha="center", va="top")

ax.set_xscale("log")
ax.set_xlim(4.5e-3, 3.2); ax.set_ylim(-0.18, 2.6)
ax.set_xlabel(r"cell size [\si{mm}]")
ax.set_ylabel(r"$\gamma_2=\Delta\kappa_4/\kappa_2^2$")
fs.despine(ax)
hk = [Line2D([], [], color=fs.COLORS["rectilinear"], lw=1.4, marker=fs.MARKERS["rectilinear"],
             ms=4, mec="white", mew=0.5, label="rectilinear"),
      Line2D([], [], color=fs.COLORS["gyroid"], lw=1.4, marker=fs.MARKERS["gyroid"],
             ms=4, mec="white", mew=0.5, label="gyroid"),
      Line2D([], [], color=fs.PHYS["Urban"], ls="", marker="D", ms=4, label="Geant4 Urban")]
ax.legend(handles=hk, loc="center left", fontsize=6.2, handletextpad=0.5,
          labelspacing=0.3, borderaxespad=0.4)
fs.save(fig, "fig_homog_boundary")
