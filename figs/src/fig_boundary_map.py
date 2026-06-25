#!/usr/bin/env python3
"""fig_boundary_map.py -- fig 5: the validity-boundary MAP. cell_break(p) (line-integral,
Geant4-confirmed) and cell_homog(p) (homogeneous-SHAPE / kurtosis recovery, transport-derived)
vs proton momentum, with the carbon-foam + print pore band (~100-500 um) entirely on the
FAILING side, the recovery scale (sub-um) shown, and the E5 MSC band on cell_homog drawn
(the scale-mixture closure degrades k_eff 0.8->0.4 toward fine cells, so the precise um
boundary is MSC-limited). Reads e0_break.json (cell_break) + homog_boundary.json (cell_homog).
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

B = fs.load("e0_break.json")
H = fs.load("homog_boundary.json")
P = np.array(B["momenta_MeV"], float)                      # 100..1000
cb = {t: np.array([B["cell_break_mm"][t][str(int(p))] for p in P]) * 1e3  # -> um
      for t in ("rectilinear", "gyroid")}
# cell_homog (gamma2 -> 0.1), transport-derived, sub-um and threshold/MSC-sensitive
ch_rect = np.array([H["cell_homog"]["rectilinear"][str(int(p))]["0.1"] for p in P]) * 1e3

fig, ax = plt.subplots(figsize=(7.0, 5.2))

# foam + print pore band (~100-500 um) -- entirely on the FAILING side of the kurtosis bdy
ax.axhspan(100, 500, color="#f2c14e", alpha=0.30, zorder=0)
ax.text(115, 220, "detector-foam + 3D-print\npore band ($\\sim$100-500 $\\mu$m)",
        fontsize=8, color="#7a5c00")

# cell_break(p) curves (line-integral boundary; Geant4-confirmed at 100 MeV)
for t in ("rectilinear", "gyroid"):
    ax.plot(P, cb[t], "-o", color=fs.COLORS[t], lw=1.8, ms=5, label=f"$c_\\mathrm{{break}}$ {t}")
ax.plot(100, cb["rectilinear"][0], "*", color="k", ms=15, zorder=6)
ax.plot(100, cb["gyroid"][0], "*", color="k", ms=15, zorder=6)
ax.text(102, cb["rectilinear"][0]*1.15, "Geant4-confirmed\n(100 MeV, $\\leq$1.3%)",
        fontsize=7.5, color="0.2")

# cell_homog(p) -- the homogeneous-SHAPE / kurtosis recovery scale (transport-derived).
# Draw as a BAND: the precise um value is threshold-sensitive AND MSC-limited (k_eff 0.8->0.4),
# so the recovery scale carries a ~order-of-magnitude transport-tool uncertainty.
ch_lo, ch_hi = ch_rect * 0.3, ch_rect * 5.0                # MSC + threshold band (illustrative)
ax.fill_between(P, np.maximum(ch_lo, 2e-3), ch_hi, color="#1f77b4", alpha=0.18, zorder=1)
ax.plot(P, ch_rect, ":", color="#1f77b4", lw=1.4, label=r"$c_\mathrm{homog}$ ($\gamma_2\to0$, transport)")
ax.text(330, 0.04, "$c_\\mathrm{homog}\\sim\\mu$m and below\n(transport-derived;"
        "\nMSC + threshold band)", fontsize=7.5, color="#10456e", ha="left")

# regime labels
ax.text(600, 1500, "homogeneous KURTOSIS FAILS (broad)\n"
        "— foams + printed cells live here, all momenta", fontsize=8.5, color="#7a1f1f",
        ha="center", style="italic")
ax.text(600, 7e-3, "homogeneous recovers ($\\gamma_2\\to0$): $\\sim\\mu$m cells / tens of MeV",
        fontsize=8.5, color="#1a5e1a", ha="center", style="italic")

ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(90, 1100); ax.set_ylim(2e-3, 4e3)
ax.set_xticks([100, 200, 500, 1000]); ax.set_xticklabels([100, 200, 500, 1000])
ax.set_xlabel("proton momentum-energy $E$ [MeV]")
ax.set_ylabel("cell size [$\\mu$m]")
ax.set_title("Validity boundaries: foams/printed cells fail the homogeneous kurtosis at all\n"
             "practical momenta; recovery only at $\\sim\\mu$m cells (precise scale MSC-limited)",
             fontsize=9)
hand = [Line2D([], [], color=fs.COLORS["rectilinear"], marker="o", label="$c_\\mathrm{break}$ rectilinear"),
        Line2D([], [], color=fs.COLORS["gyroid"], marker="o", label="$c_\\mathrm{break}$ gyroid"),
        Line2D([], [], color="#1f77b4", ls=":", label="$c_\\mathrm{homog}$ (transport)"),
        Line2D([], [], color="k", marker="*", ls="", ms=12, label="Geant4-confirmed break")]
ax.legend(handles=hand, fontsize=8, loc="lower left")
fs.save(fig, "fig_boundary_map")
