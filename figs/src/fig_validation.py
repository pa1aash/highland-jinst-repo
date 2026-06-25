#!/usr/bin/env python3
"""fig_validation.py -- fig 2: Geant4 validation of the engine + transport tool.
(A) Highland width agreement (S3): sigma_core/theta0 - 1 at the headline 16 mm slab, all
    energies, inside the few-% physical Highland offset band.
(B) transport-aware Delta_kappa4 vs full Geant4 at the validation cells (rect+gyroid,
    2.5/1.0/0.5 mm) on a y=x agreement axis (Geant4 error bars shown), PLUS the 0.2 mm rect
    FOAM-SCALE in-band point marked distinctly (break-ratio 0.854 vs transport 0.868).
Reads transport_vs_g4.json + foam_spotcheck.json; Highland residuals are the locked S3 numbers.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

TG = fs.load("transport_vs_g4.json")
FO = fs.load("foam_spotcheck.json")
# locked S3 Highland residuals at 16 mm (VALIDATION.md s4)
hi_res = {200: -3.07, 500: -3.65, 1000: -3.31}

fig, ax = plt.subplots(1, 2, figsize=(11.0, 4.6))

# ---- (A) Highland width ----
es = sorted(hi_res)
ax[0].axhspan(-5, 0, color="0.92", zorder=0)
ax[0].axhline(0, color="0.4", lw=1.0)
ax[0].bar(range(len(es)), [hi_res[e] for e in es], color="#1f77b4", edgecolor="k", lw=0.5, width=0.55)
ax[0].set_xticks(range(len(es))); ax[0].set_xticklabels([f"{e} MeV" for e in es])
ax[0].set_ylabel(r"$\sigma_\mathrm{core}/\theta_0^\mathrm{Highland} - 1$  (16 mm)")
ax[0].set_ylim(-5, 1)
ax[0].set_title("(A) Highland width validation (solid slab):\nfew-% physical offset, step-converged", fontsize=9)
for i, e in enumerate(es):
    ax[0].text(i, hi_res[e] - 0.25, f"{hi_res[e]:.2f}%", ha="center", fontsize=8)

# ---- (B) transport Delta_kappa4 vs Geant4 ----
mk = {"rectilinear": "o", "gyroid": "^"}
for r in TG:
    name = r["name"]; c = fs.COLORS[name]
    g4, lo, hi, ta = r["dk4_g4"], r["dk4_g4_lo"], r["dk4_g4_hi"], r["dk4_ta"]
    ax[1].errorbar(ta * 1e10, g4 * 1e10,
                   yerr=[[(g4 - lo) * 1e10], [(hi - g4) * 1e10]],
                   fmt=mk[name], color=c, ms=7, capsize=3, mec="k", mew=0.4, zorder=4)
# y = x
lim = [1.5, 5.0]
ax[1].plot(lim, lim, "k--", lw=1.0, alpha=0.7, label="$y=x$ (transport = Geant4)")
ax[1].set_xlim(*lim); ax[1].set_ylim(*lim)
ax[1].set_xlabel(r"transport-aware $\Delta\kappa_4\ [10^{-10}\,\mathrm{rad}^4]$")
ax[1].set_ylabel(r"full Geant4 $\Delta\kappa_4\ [10^{-10}\,\mathrm{rad}^4]$")
ax[1].set_title("(B) transport tool vs Geant4 (200 MeV, 2.5/1.0/0.5 mm)\n"
                "+ 0.2 mm foam-scale in-band check", fontsize=9)
# foam-scale in-band validation annotation (break ratio, the clean observable)
fr = FO["by_topo"]["rectilinear"]["by_res"]["8"]
ratio = fr["gamma2"] / fr["gamma2_straight"]
ax[1].text(0.04, 0.94, f"0.2 mm rect foam (in-band):\nbreak-ratio {ratio:.3f} vs transport 0.868"
           f"\n$\\gamma_2^\\mathrm{{G4}}$={fr['gamma2']:.2f} ($\\gg$0)", transform=ax[1].transAxes,
           fontsize=7.5, va="top", color="#7a1f1f",
           bbox=dict(boxstyle="round", fc="#fdeaea", ec="#7a1f1f", lw=0.6))
hand = [Line2D([], [], marker="o", ls="", color=fs.COLORS["rectilinear"], mec="k", mew=0.4, label="rectilinear"),
        Line2D([], [], marker="^", ls="", color=fs.COLORS["gyroid"], mec="k", mew=0.4, label="gyroid"),
        Line2D([], [], ls="--", color="k", label="$y=x$")]
ax[1].legend(handles=hand, fontsize=8, loc="lower right")

fig.tight_layout()
fs.save(fig, "fig_validation")
