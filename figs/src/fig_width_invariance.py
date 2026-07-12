#!/usr/bin/env python3
"""fig_width_invariance.py -- Result 1: the width is geometry-blind.

Categorical x-axis grouped by topology, sub-grouped by fill fraction (0.20-0.50);
energy encoded by marker fill (200 open / 500 half / 1000 full); +/-8% band shaded,
line at 1.00. ALL campaign configurations with a width measurement are shown,
including diamond and the thin-flagged Voronoi point: the `thin` flag is a
Delta-kappa4-stability QC cut and does not apply to the width observable
(fresh-eyes review, refinement round). 200+500 MeV everywhere, 1000 MeV for the
three periodic families.
Reads e2_results_combined.json + e2_results_m3_1000.json.
"""
from __future__ import annotations
import collections
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

J2 = fs.load("e2_results_combined.json")
J1 = fs.load("e2_results_m3_1000.json")
rows = [r for r in J2["rows"] + J1["rows"]
        if np.isfinite(r.get("f_width") or np.nan) and r["f_designed"] > 0]

TOPOS = ["rectilinear", "schwarzp", "gyroid", "diamond", "voronoi"]
FILLS = [0.20, 0.30, 0.40, 0.50]

# ---- x-layout (units): symmetric per-cluster energy dodge, wide fill/group gaps ----
S = 0.60    # energy dodge step within a fill cluster (markers sit side by side)
FS = 1.85   # spacing between fill clusters inside a topology group
GGAP = 2.10  # gap between topology groups (a separator line sits in it)
GBASE = (len(FILLS) - 1) * FS + GGAP   # per-group x stride
MS = 4.8    # marker size (large enough to read energy fill, small enough not to merge)

# diamond is the receding grey series; darken it locally so it does not vanish
# into the grey +/-8% reference band (design encoding = grey thin diamond kept).
DIAMOND_C = "#565656"


def topo_color(t):
    return DIAMOND_C if t == "diamond" else fs.COLORS[t]


fig, ax = plt.subplots(figsize=(fs.FULL, fs.FULL * 0.44))
ax.axhspan(0.92, 1.08, color=fs.FAINT, alpha=0.30, lw=0, zorder=0)
ax.axhline(1.0, color=fs.HERO, lw=1.1, zorder=1)

# group rows by (topology, fill) so energies can be dodged symmetrically about
# each cluster centre -- no marker is ever hidden behind another.
clusters = collections.defaultdict(list)
for r in rows:
    clusters[(r["topology"], round(r["f_designed"], 2))].append(r)

for (t, f), rs in clusters.items():
    ti, fi = TOPOS.index(t), FILLS.index(f)
    xc = ti * GBASE + fi * FS
    rs = sorted(rs, key=lambda r: int(r["E"]))
    n = len(rs)
    for k, r in enumerate(rs):
        x = xc + (k - (n - 1) / 2) * S
        ax.plot(x, r["f_width"] / r["f_designed"], fs.MARKERS[t], ms=MS,
                mew=1.0, alpha=0.95, zorder=3, **fs.estyle(r["E"], topo_color(t)))

# group separators + coloured group labels (direct topology labelling)
for ti, t in enumerate(TOPOS):
    if ti:
        ax.axvline(ti * GBASE - GGAP / 2, color=fs.FAINT, lw=0.6, zorder=0)
    ax.text(ti * GBASE + 1.5 * FS, 1.122, fs.TOPO_LABEL[t], ha="center",
            fontsize=10, color=topo_color(t))
ax.set_xticks([ti * GBASE + fi * FS
               for ti in range(len(TOPOS)) for fi in range(len(FILLS))])
ax.set_xticklabels([f"{f:.1f}" for _ in TOPOS for f in FILLS], fontsize=8.5)
ax.set_xlabel(r"fill fraction $f$")
ax.set_ylabel(r"$\kappa_2^\mathrm{struct}/\kappa_2^\mathrm{solid}$")
ax.set_xlim(-1.1, (len(TOPOS) - 1) * GBASE + (len(FILLS) - 1) * FS + 1.1)
ax.set_ylim(0.905, 1.14)
ax.set_yticks([0.95, 1.00, 1.05, 1.10])
# label the reference band once, in empty space above the rectilinear cluster
ax.text(0.011, 1.052, r"$\pm 8\%$ band", ha="left", va="center",
        fontsize=9, color=fs.MUTE)
# annotate the single largest deviation (Voronoi f=0.30) -- the worst case
xdev = 4 * GBASE + 1 * FS
ax.annotate(r"max $7.9\%$", xy=(xdev, 1.079), xytext=(xdev - 4.6, 1.104),
            fontsize=8.5, color=fs.COLORS["voronoi"], ha="center", va="bottom",
            arrowprops=dict(arrowstyle="-", color=fs.COLORS["voronoi"], lw=0.7,
                            shrinkA=2, shrinkB=3))
fs.despine(ax)

en_h = [Line2D([], [], marker="o", ls="", ms=6.0, label=rf"\SI{{{E}}}{{MeV}}",
               **fs.estyle(E, fs.MUTE)) for E in (200, 500, 1000)]
leg = ax.legend(handles=en_h, loc="lower right", ncol=3, fontsize=9, columnspacing=1.0,
                handletextpad=0.4, borderaxespad=0.4, title="energy (marker fill)",
                frameon=False)
leg.get_title().set_fontsize(9)
leg.set_zorder(6)
fs.save(fig, "fig_width_invariance")
