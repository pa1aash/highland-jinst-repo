#!/usr/bin/env python3
"""fig_break_boundary.py -- S5-verify Phase 3. cell_break vs momentum (rect,
gyroid; 10% threshold with a 5-20% threshold-sensitivity band) against reference
bands: FDM nozzle range, SLA resin, and the detector carbon-foam pore band
(~100-500 µm; ATLAS/ALICE carbon-foam staves [atlasibl2018, feher2022]). The
operational message: the Geant4-confirmed validity boundary cell_break(p) sweeps
through the carbon-foam pore band across feasible proton momenta.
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
cells = J["cells_mm"]; momenta = J["momenta_MeV"]


def cbreak(name, p, thr):
    cur = sorted([(c, J["grid"][f"{name}|{p}|{c}"]["ratio"]) for c in cells],
                 key=lambda t: -t[0])
    tg = 1 - thr
    for i in range(1, len(cur)):
        (c0, r0), (c1, r1) = cur[i-1], cur[i]
        if r0 >= tg and r1 < tg:
            return float(np.exp(np.log(c0)+(tg-r0)*(np.log(c1)-np.log(c0))/(r1-r0)))
    return None


fig, ax = plt.subplots(figsize=(7.4, 5.0))
FOAM = (0.10, 0.50)   # mm, carbon-foam pore band
ax.axhspan(*FOAM, color="#6a51a3", alpha=0.16, zorder=0)
ax.text(1020, 0.5, "carbon-foam pore band\n~100–500 µm (ATLAS/ALICE staves)",
        fontsize=7.5, color="#54278f", va="top", ha="right")
ax.axhspan(0.4, 0.8, color="0.85", alpha=0.6, zorder=0)
ax.text(1020, 0.78, "FDM nozzle 0.4–0.8 mm", fontsize=7.5, color="0.3", va="top", ha="right")
ax.axhline(0.05, color="#2b8cbe", ls=":", lw=1.2)
ax.text(105, 0.052, "SLA ~0.05 mm", fontsize=7.5, color="#2b8cbe")

colors = {"rectilinear": "#d62728", "gyroid": "#1f77b4"}
floor = min(cells)  # None == break below smallest cell tested
clip = lambda v: v if v is not None else floor
for name in ("rectilinear", "gyroid"):
    b10 = [clip(cbreak(name, p, 0.10)) for p in momenta]
    b05 = [clip(cbreak(name, p, 0.05)) for p in momenta]
    b20 = [clip(cbreak(name, p, 0.20)) for p in momenta]
    ax.plot(momenta, b10, "o-", color=colors[name], lw=1.8, label=f"{name} (10%)")
    ax.fill_between(momenta, b05, b20, color=colors[name], alpha=0.15)

ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("proton kinetic energy [MeV]")
ax.set_ylabel("validity-boundary cell size cell_break(p) [mm]")
ax.set_xticks(momenta); ax.set_xticklabels([str(m) for m in momenta])
ax.set_xlim(90, 1100); ax.set_ylim(0.03, 1.3)
ax.set_title("Homogeneous-approx validity boundary vs momentum "
             "(shaded = 5–20% threshold band)", fontsize=9.5)
ax.legend(fontsize=8, loc="upper right")
ax.grid(True, which="both", alpha=0.25)
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_break_boundary.pdf")
fig.savefig(out)
print("wrote", out)
