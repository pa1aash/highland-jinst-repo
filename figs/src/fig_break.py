#!/usr/bin/env python3
"""fig_break.py -- F5, the break figure (S5 rebuilt).

Transport-aware break map: ratio Δκ4_TA/Δκ4_LI = Var(t_actual)/Var(t_straight)
vs internal cell size, one curve per momentum, both topologies (rect solid,
gyroid dashed). The print limit (FDM 0.5 mm) and the analytic lateral-scattering
scale y_rms(p) are marked. The break threshold (ratio = 0.90) locates
cell_break(p). Geant4 validation points (Phase B4/D) overplotted where available.
"""
from __future__ import annotations
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
J = json.load(open(os.path.join(ROOT, "data", "analysis", "e0_break.json")))
cells = J["cells_mm"]
momenta = J["momenta_MeV"]
fdm = J["print_FDM_mm"]
colors = {100: "#d62728", 200: "#ff7f0e", 500: "#2ca02c", 1000: "#1f77b4"}

fig, ax = plt.subplots(figsize=(7.4, 4.8))
ax.axvspan(min(cells) * 0.7, fdm, color="0.93", zorder=0)
ax.axvline(fdm, color="0.4", lw=1.2)
ax.text(fdm * 1.04, 0.30, "FDM print\nlimit 0.5 mm", fontsize=8, color="0.3")
ax.axhline(1.0, color="k", lw=0.7)
ax.axhline(0.90, color="0.5", ls="--", lw=0.9)
ax.text(2.6, 0.91, "break threshold (10%)", fontsize=7.5, color="0.4")

for name, ls, mk in (("rectilinear", "-", "o"), ("gyroid", "--", "s")):
    for p in momenta:
        rr = [J["grid"][f"{name}|{p}|{c}"]["ratio"] for c in cells]
        ax.plot(cells, rr, ls, color=colors[p], lw=1.5, marker=mk, ms=2.5,
                label=f"{name[:4]} {p} MeV" if name == "rectilinear" or p == 100 else None)
        bc = J["cell_break_mm"][name][str(p)]
        if bc:
            ax.plot([bc], [0.90], "v", color=colors[p], ms=7, mec="k", mew=0.4)

# Geant4 validation overlay (ratio TA/LI ~ measured Δκ4_G4/Δκ4_LI), if present
g4 = os.path.join(ROOT, "data", "analysis", "transport_vs_g4.json")
if os.path.exists(g4):
    for r in json.load(open(g4)):
        if r.get("dk4_li"):
            ax.errorbar([r["cell"]], [r["dk4_g4"] / r["dk4_li"]],
                        yerr=[[(r["dk4_g4"] - r["dk4_g4_lo"]) / r["dk4_li"]],
                              [(r["dk4_g4_hi"] - r["dk4_g4"]) / r["dk4_li"]]],
                        fmt="*", color="k", ms=11, zorder=5)

ax.set_xscale("log")
ax.set_xlabel("internal cell size [mm]")
ax.set_ylabel(r"$\Delta\kappa_4^{\rm TA}/\Delta\kappa_4^{\rm LI}=\mathrm{Var}(t_{\rm act})/\mathrm{Var}(t_{\rm str})$")
ax.set_xlim(max(cells) * 1.3, min(cells) * 0.75)
ax.set_ylim(0.25, 1.05)
ax.set_title("F5 — transport-aware homogeneous-approximation break map "
             "(★ = full Geant4)", fontsize=9.5)
ax.legend(fontsize=6.8, loc="lower right", ncol=2, framealpha=0.9)
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_break.pdf")
fig.savefig(out)
print("wrote", out)
