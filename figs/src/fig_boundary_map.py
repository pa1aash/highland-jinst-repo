#!/usr/bin/env python3
"""fig_boundary_map.py -- MONEY FIGURE #2: the validity-boundary map (radically restrained).
Exactly two boundaries -- c_break (line-integral; gyroid..rect band, Geant4-confirmed point)
and c_homog (homogeneous-shape; transport-derived soft band) -- plus the foam pore band and the
recovery region. Two short region labels only; ALL prose lives in the caption. Science
unchanged. Reads e0_break.json + homog_boundary.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

B = fs.load("e0_break.json")
H = fs.load("homog_boundary.json")
P = np.array(B["momenta_MeV"], float)
cb = {t: np.array([B["cell_break_mm"][t][str(int(p))] for p in P]) * 1e3 for t in ("rectilinear", "gyroid")}
ch = np.array([H["cell_homog"]["rectilinear"][str(int(p))]["0.1"] for p in P]) * 1e3

fig, ax = plt.subplots(figsize=(fs.SINGLE, fs.SINGLE * 1.02))

# foam + print pore band (the failing region the reader cares about)
ax.axhspan(100, 500, color=fs.FOAM, alpha=0.55, lw=0, zorder=1)

# c_break: a thin band between the two topologies + a single guide curve
ax.fill_between(P, cb["gyroid"], cb["rectilinear"], color=fs.HERO, alpha=0.10, lw=0, zorder=2)
ax.plot(P, cb["rectilinear"], "-", color=fs.HERO, lw=1.3, zorder=4)
ax.plot(P, cb["gyroid"], "-", color=fs.HERO, lw=0.7, alpha=0.55, zorder=4)
# one emphasised Geant4-confirmed marker
ax.plot(100, cb["rectilinear"][0], fs.MARKERS["rectilinear"], color=fs.COLORS["rectilinear"],
        ms=5.5, mec="white", mew=0.6, zorder=6)

# c_homog: soft transport-derived band (threshold + MSC uncertainty), no text on it
ax.fill_between(P, ch * 0.25, ch * 5.0, color=fs.PHYS["WentzelVI"], alpha=0.16, lw=0, zorder=2)
ax.plot(P, ch, ":", color=fs.PHYS["WentzelVI"], lw=1.2, zorder=4)

# two short region labels only, in whitespace
ax.text(150, 1500, r"homogeneous \emph{shape} fails", fontsize=7, color="#7a2a22", zorder=7)
ax.text(150, 6e-3, "homogeneous recovers", fontsize=7, color="#2a5a3a", zorder=7)
# minimal direct labels for the two boundaries
ax.text(560, cb["rectilinear"][-1] * 1.25, r"$c_\mathrm{break}$", fontsize=7.5, color=fs.HERO, ha="left")
ax.text(560, ch[-1] * 2.2, r"$c_\mathrm{homog}$", fontsize=7.5, color=fs.PHYS["WentzelVI"], ha="left")
ax.text(540, 135, "foam / print band", fontsize=6.4, color=fs.FOAM_EDGE, va="center", ha="center")

ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(92, 1100); ax.set_ylim(2e-3, 4e3)
ax.set_xticks([100, 200, 500, 1000]); ax.set_xticklabels(["100", "200", "500", "1000"])
ax.set_xlabel(r"proton energy $E$ [\si{MeV}]")
ax.set_ylabel(r"cell size [\si{\micro\metre}]")
fs.despine(ax)
fs.save(fig, "fig_boundary_map")
