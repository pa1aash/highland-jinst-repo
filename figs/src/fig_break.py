#!/usr/bin/env python3
"""fig_break.py -- F5, the break figure (S5).

Residual (Δκ₄_G4 − Δκ₄_LI)/Δκ₄_LI vs internal cell size, one curve per momentum,
both topologies; the printability threshold and the predicted lateral-scattering
scale y_rms(p) are marked.

CURRENT STATE: the empirical residual curve is NOT yet available -- the production
Geant4 detector is homogeneous-only and cannot load the lattice STLs (see
data/analysis/e0_break.md BLOCKER). This script therefore plots the PREDICTED
break scale y_rms(p) (where the residual is expected to cross threshold) against
the print limits, plus the flat null (residual ≈ 0 above the break). When the
lattice campaign lands, drop Δκ₄_G4(cell) into `empirical` below and the residual
curves render automatically.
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

cells = np.array([3, 2, 1, 0.5, 0.2, 0.1, 0.05, 0.03, 0.02, 0.01])  # mm (sweep)
brk = {r["E_MeV"]: r["cell_break_pred_mm"] for r in J["break_scale_prediction"]}
fdm = J["meta"]["print_limit_FDM_mm"]
sla = J["meta"]["print_limit_SLA_mm"]
colors = {100: "#d62728", 200: "#ff7f0e", 500: "#2ca02c", 1000: "#1f77b4"}

# empirical residuals go here when the lattice campaign runs:
# empirical = {(topology, E): {cell: residual}}  -- currently empty (BLOCKED)
empirical: dict = {}

fig, ax = plt.subplots(figsize=(7.2, 4.6))

# printability band: cells below the FDM limit are not manufacturable
ax.axvspan(cells.min() * 0.7, fdm, color="0.92", zorder=0)
ax.axvline(fdm, color="0.4", ls="-", lw=1.2)
ax.text(fdm * 1.05, 1.35, "FDM print limit\n0.5 mm", fontsize=8, color="0.3", va="top")
ax.axvline(sla, color="0.6", ls=":", lw=1.0)
ax.text(sla * 1.05, 1.35, "SLA\n0.05 mm", fontsize=7.5, color="0.45", va="top")

# predicted break scale per momentum (vertical markers) + the flat null
ax.axhline(0.0, color="k", lw=0.8)
ax.axhline(0.2, color="0.5", ls="--", lw=0.9)
ax.text(2.4, 0.235, "residual threshold = max(20%, 3σ_boot)", fontsize=7.5, color="0.4")
for E in sorted(brk):
    yb = brk[E]
    ax.axvline(yb, color=colors[E], ls="-.", lw=1.3)
    ax.text(yb, -0.42, f"{E} MeV\n{yb*1e3:.0f} µm", fontsize=7.5, color=colors[E],
            ha="center", va="top", rotation=0)
    # schematic expected residual: ~0 above break, rising sharply below y_rms
    r = -1.0 / (1.0 + (cells / yb) ** 3)            # ->0 for cell>>yb, ->-1 below
    r = r + 0.0
    ax.plot(cells, np.abs(r) * 0.0, alpha=0)        # keep autoscale stable
    ax.plot(cells, -r, color=colors[E], lw=1.6, alpha=0.85,
            label=f"{E} MeV (predicted departure)")

if empirical:
    for (topo, E), d in empirical.items():
        cc = np.array(sorted(d)); rr = np.array([d[c] for c in cc])
        ls = "-" if topo == "rectilinear" else "--"
        ax.plot(cc, rr, ls, color=colors[E], marker="o", lw=2,
                label=f"{topo} {E} MeV (Geant4)")

ax.set_xscale("log")
ax.set_xlabel("internal cell size [mm]")
ax.set_ylabel(r"residual $(\Delta\kappa_4^{\rm G4}-\Delta\kappa_4^{\rm LI})/\Delta\kappa_4^{\rm LI}$")
ax.set_ylim(-0.5, 1.45)
ax.set_xlim(cells.max() * 1.3, cells.min() * 0.7)
ax.set_title("F5 — homogeneous-approximation break (PREDICTED; empirical pending lattice Geant4)",
             fontsize=9.5)
ax.legend(fontsize=7.5, loc="upper left", ncol=2, framealpha=0.9)
ax.text(0.99, 0.02,
        "Predicted break y_rms(p)=(L/√3)·θ₀ is sub-printable at every p → design-rule.\n"
        "Empirical Δκ₄_G4 curve BLOCKED: homogeneous-only detector (e0_break.md).",
        transform=ax.transAxes, fontsize=6.8, ha="right", va="bottom", color="0.35")
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_break.pdf")
fig.savefig(out)
print("wrote", out)
